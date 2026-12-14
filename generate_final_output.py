import os
import json
from app.ai.inference import analyze_image
from app.forensic.hashing import calculate_sha256

def format_output(file_path, filename):
    sha = calculate_sha256(file_path)
    res = analyze_image(file_path, spectrum_out_path=f"results/{filename}_fft.jpg")

    return {
        "evidence_id": "DF-" + os.urandom(4).hex().upper(),
        "filename": filename,
        "file_type": "image/jpeg",
        "sha256": sha,
        "verdict": res["verdict"],
        "is_ai": res["is_ai"],
        "confidence": res["confidence"],
        "score": res["score"],
        "status": "High probability of AI synthesis/manipulation" if res["is_ai"] else "High probability of authentic photographic capture",
        "indicators": res["indicators"],
        "visual_maps": {
            "ela_map": f"/results/{filename}_ela.jpg",
            "fft_spectrum_map": f"/results/{filename}_fft.jpg"
        },
        "pdf_report": f"/report/DF-{os.urandom(4).hex().upper()}"
    }

print("==================================================================================")
print("                       DEEPFORENSIC AI SYSTEM SAMPLE OUTPUT                       ")
print("==================================================================================")

ai_sample = os.path.join(os.path.dirname(__file__), "dataset", "val", "ai", "ai_0001.jpg")
real_sample = os.path.join(os.path.dirname(__file__), "dataset", "val", "real", "real_0001.jpg")

if os.path.exists(ai_sample):
    print("\n[OUTPUT 1: AI GENERATED / DEEPFAKE IMAGE TEST]")
    ai_out = format_output(ai_sample, "ai_generated_evidence.jpg")
    print(json.dumps(ai_out, indent=2))

if os.path.exists(real_sample):
    print("\n[OUTPUT 2: AUTHENTIC / REAL IMAGE TEST]")
    real_out = format_output(real_sample, "authentic_camera_photo.jpg")
    print(json.dumps(real_out, indent=2))

print("==================================================================================\n")
