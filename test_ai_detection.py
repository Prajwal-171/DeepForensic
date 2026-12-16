import os, glob
from app.ai.inference import analyze_image

print("=== TESTING AI SYNTHETIC IMAGES ===")
ai_files = glob.glob("dataset/val/ai/*.jpg")[:5]
for f in ai_files:
    r = analyze_image(f)
    print(f"File: {os.path.basename(f)} | Score: {r['score']}% | Verdict: {r['verdict']}")

print("\n=== TESTING REAL PHOTOGRAPHS ===")
real_files = glob.glob("dataset/val/real/*.jpg")[:5]
for f in real_files:
    r = analyze_image(f)
    print(f"File: {os.path.basename(f)} | Score: {r['score']}% | Verdict: {r['verdict']}")
