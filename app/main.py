import os, uuid, mimetypes, json, cv2, shutil, numpy as np
from datetime import datetime
from typing import Optional, Dict, Any
from fastapi import FastAPI, UploadFile, File, Request, Depends, HTTPException, status
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from backend.app.core.database import Base, engine, get_db
from backend.app.models.user import User
from backend.app.core.security import hash_password, verify_password, create_access_token, decode_access_token
from app.forensic.hashing import calculate_sha256
from app.forensic.metadata import extract_image_metadata
from app.forensic.ela import create_ela
from app.forensic.video_analysis import sample_video
from app.ai.inference import analyze_image
from app.reports.generator import generate_report
from app.rag.agent import agent_instance

# Create DB Tables automatically
Base.metadata.create_all(bind=engine)

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOADS = os.path.join(BASE, "uploads")
RESULTS = os.path.join(BASE, "results")
REPORTS = os.path.join(BASE, "reports")
ZIP_PATH = os.path.join(BASE, "DeepForensic_Project.zip")

os.makedirs(UPLOADS, exist_ok=True)
os.makedirs(RESULTS, exist_ok=True)
os.makedirs(REPORTS, exist_ok=True)

app = FastAPI(title="DeepForensic AI")

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=os.path.join(BASE, "static")), name="static")
app.mount("/results", StaticFiles(directory=RESULTS), name="results")

# Schemas
class RegisterSchema(BaseModel):
    full_name: str
    username: str
    email: str
    password: str
    requested_role: str = "Investigator"
    purpose: str

class LoginSchema(BaseModel):
    username_or_email: str
    password: str

class AgentQuerySchema(BaseModel):
    query: str
    evidence_data: Optional[Dict[str, Any]] = None

# Unique Feature: High-pass Pixel Noise Heatmap Generator
def generate_noise_heatmap(image_path, output_path):
    img = cv2.imread(image_path)
    if img is None:
        return None
    blur = cv2.GaussianBlur(img, (5, 5), 0)
    noise = cv2.absdiff(img, blur)
    gray_noise = cv2.cvtColor(noise, cv2.COLOR_BGR2GRAY)
    heatmap = cv2.applyColorMap(cv2.normalize(gray_noise, None, 0, 255, cv2.NORM_MINMAX), cv2.COLORMAP_JET)
    cv2.imwrite(output_path, heatmap)
    return output_path

# HTML Routes
@app.get("/", response_class=HTMLResponse)
def root():
    return RedirectResponse(url="/login")

@app.get("/login", response_class=HTMLResponse)
def login_page():
    with open(os.path.join(BASE, "templates", "login.html"), encoding="utf-8") as f:
        return f.read()

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page():
    with open(os.path.join(BASE, "templates", "index.html"), encoding="utf-8") as f:
        return f.read()

@app.get("/download-zip")
def download_zip():
    if os.path.exists(ZIP_PATH):
        return FileResponse(ZIP_PATH, media_type="application/zip", filename="DeepForensic_Project.zip")
    raise HTTPException(status_code=404, detail="ZIP file not found")

# Forensic AI Agent Chat Endpoint
@app.post("/api/v1/assistant/chat")
def assistant_chat(payload: AgentQuerySchema):
    return agent_instance.generate_response(payload.query, payload.evidence_data)

# Auth Endpoints
@app.post("/api/auth/register")
def register_user(payload: RegisterSchema, db: Session = Depends(get_db)):
    existing = db.query(User).filter(
        (User.username == payload.username) | (User.email == payload.email)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username or Email already registered")

    user = User(
        full_name=payload.full_name,
        username=payload.username,
        email=payload.email,
        hashed_password=hash_password(payload.password),
        requested_role=payload.requested_role,
        role=payload.requested_role,
        purpose=payload.purpose,
        is_active=True,
        is_approved=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token({"sub": str(user.id), "username": user.username, "role": user.role})
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "username": user.username,
            "role": user.role
        }
    }

@app.post("/api/auth/login")
def login_user(payload: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        (User.username == payload.username_or_email) | (User.email == payload.username_or_email)
    ).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username/email or password")

    token = create_access_token({"sub": str(user.id), "username": user.username, "role": user.role})
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "username": user.username,
            "role": user.role
        }
    }

# Analysis Endpoint
@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    evidence_id = "DF-" + uuid.uuid4().hex[:8].upper()
    safe_name = os.path.basename(file.filename or "evidence")
    path = os.path.join(UPLOADS, evidence_id + "_" + safe_name)
    with open(path, "wb") as f:
        f.write(await file.read())

    sha = calculate_sha256(path)
    ext = os.path.splitext(safe_name)[1].lower()
    is_video = ext in [".mp4", ".avi", ".mov", ".mkv", ".webm"]

    result = {
        "evidence_id": evidence_id,
        "filename": safe_name,
        "file_type": mimetypes.guess_type(safe_name)[0] or "unknown",
        "sha256": sha,
        "uploaded": datetime.now().isoformat(timespec="seconds"),
        "score": 0,
        "verdict": "Authentic / Real Image",
        "is_ai": False,
        "confidence": 0,
        "status": "Analysis Complete",
        "indicators": [],
        "metadata": {},
        "evidence_preview": None,
        "ela": None,
        "fft": None,
        "noise_heatmap": None
    }

    if is_video:
        video = sample_video(path, os.path.join(RESULTS, evidence_id))
        scores = []
        suspicious = []
        for item in video["samples"]:
            r = analyze_image(item["path"])
            scores.append(r["score"])
            if r["is_ai"] or r["score"] >= 60.0:
                suspicious.append({
                    "timestamp": item["timestamp"],
                    "frame": item["frame"],
                    "score": r["score"],
                    "verdict": r["verdict"],
                    "image": f"/results/{evidence_id}/{os.path.basename(item['path'])}"
                })
        avg_score = round(sum(scores) / len(scores), 1) if scores else 0
        result["score"] = avg_score
        result["is_ai"] = avg_score >= 60.0 or len(suspicious) > 0
        result["verdict"] = "AI Generated / Deepfake Video" if result["is_ai"] else "Authentic / Real Video"
        result["confidence"] = round(avg_score if result["is_ai"] else (100.0 - avg_score), 1)
        result["status"] = f"Detected {len(suspicious)} AI/Deepfake sampled frames" if suspicious else "No deepfake anomalies detected across sampled frames"
        result["indicators"] = [
            f"Sampled {len(scores)} video frames at key timestamps",
            f"Flagged {len(suspicious)} frames showing AI manipulation features"
        ]
        result["video"] = video
        result["suspicious_frames"] = suspicious

        # Generate FFT, ELA, and Noise Heatmap on key extracted frame for videos
        if video["samples"] and len(video["samples"]) > 0:
            key_frame_path = video["samples"][0]["path"]
            result["evidence_preview"] = f"/results/{evidence_id}/{os.path.basename(key_frame_path)}"

            spectrum_path = os.path.join(RESULTS, f"{evidence_id}_fft.jpg")
            try:
                analyze_image(key_frame_path, spectrum_out_path=spectrum_path)
                result["fft"] = f"/results/{evidence_id}_fft.jpg"
            except Exception:
                result["fft"] = None

            ela_path = os.path.join(RESULTS, f"{evidence_id}_ela.jpg")
            try:
                create_ela(key_frame_path, ela_path)
                result["ela"] = f"/results/{evidence_id}_ela.jpg"
            except Exception:
                result["ela"] = None

            noise_path = os.path.join(RESULTS, f"{evidence_id}_noise.jpg")
            try:
                generate_noise_heatmap(key_frame_path, noise_path)
                result["noise_heatmap"] = f"/results/{evidence_id}_noise.jpg"
            except Exception:
                result["noise_heatmap"] = None
    else:
        # Copy original image to RESULTS folder for evidence_preview
        orig_preview_name = f"{evidence_id}_orig.jpg"
        orig_preview_path = os.path.join(RESULTS, orig_preview_name)
        try:
            shutil.copyfile(path, orig_preview_path)
            result["evidence_preview"] = f"/results/{orig_preview_name}"
        except Exception:
            result["evidence_preview"] = None

        meta_res = extract_image_metadata(path)
        result["metadata"] = meta_res.get("metadata", {})

        spectrum_path = os.path.join(RESULTS, f"{evidence_id}_fft.jpg")
        ai = analyze_image(path, spectrum_out_path=spectrum_path)

        result["score"] = ai["score"]
        result["is_ai"] = ai["is_ai"]
        result["verdict"] = ai["verdict"]
        result["confidence"] = ai["confidence"]
        result["indicators"] = ai["indicators"]
        result["status"] = "High probability of AI synthesis/manipulation" if ai["is_ai"] else "High probability of authentic photographic capture"
        result["fft"] = f"/results/{evidence_id}_fft.jpg"

        noise_path = os.path.join(RESULTS, f"{evidence_id}_noise.jpg")
        try:
            generate_noise_heatmap(path, noise_path)
            result["noise_heatmap"] = f"/results/{evidence_id}_noise.jpg"
        except Exception:
            result["noise_heatmap"] = None

        ela_path = os.path.join(RESULTS, f"{evidence_id}_ela.jpg")
        try:
            create_ela(path, ela_path)
            result["ela"] = f"/results/{evidence_id}_ela.jpg"
        except Exception:
            result["ela"] = None

    report_path = os.path.join(REPORTS, evidence_id + ".pdf")
    generate_report(report_path, result)
    result["report"] = f"/report/{evidence_id}"

    with open(os.path.join(RESULTS, evidence_id + ".json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, default=str)

    return result

@app.get("/report/{evidence_id}")
def report(evidence_id: str):
    path = os.path.join(REPORTS, evidence_id + ".pdf")
    if os.path.exists(path):
        return FileResponse(path, media_type="application/pdf", filename=f"{evidence_id}_report.pdf")
    return HTMLResponse(content="Report not found", status_code=404)
