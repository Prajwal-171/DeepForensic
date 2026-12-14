import os, cv2, numpy as np
from PIL import Image, ImageChops, ImageEnhance

def create_ela(path, output_path, quality=90):
    original = Image.open(path).convert("RGB")
    temp = output_path + ".tmp.jpg"
    original.save(temp, "JPEG", quality=quality)
    recompressed = Image.open(temp).convert("RGB")
    diff = ImageChops.difference(original, recompressed)
    extrema = diff.getextrema()
    max_diff = max(v[1] for v in extrema) or 1
    scale = 255.0 / max_diff
    ela = ImageEnhance.Brightness(diff).enhance(scale)
    ela.save(output_path)
    if os.path.exists(temp):
        os.remove(temp)

def analyze_ela_score(path, quality=90):
    """
    Computes JPEG Error Level Analysis (ELA) anomaly score.
    Detects re-compression discrepancies between swapped faces and background graphics.
    """
    try:
        original = Image.open(path).convert("RGB")
        temp = path + ".ela_calc.jpg"
        original.save(temp, "JPEG", quality=quality)
        recompressed = Image.open(temp).convert("RGB")
        diff = ImageChops.difference(original, recompressed)
        diff_np = np.array(diff, dtype=np.float32)

        if os.path.exists(temp):
            os.remove(temp)

        mean_diff = float(np.mean(diff_np))
        std_diff = float(np.std(diff_np))
        max_diff = float(np.max(diff_np))

        ela_score = 10.0
        indicators = []

        if max_diff > 150.0 and std_diff > 8.0:
            ela_score += 45.0
            indicators.append("High JPEG re-compression discrepancy (Face-swap / splicing artifact)")
        elif max_diff > 100.0:
            ela_score += 25.0
            indicators.append("Inconsistent error levels across image regions")

        return {
            "ela_score": min(100.0, ela_score),
            "indicators": indicators,
            "max_diff": max_diff,
            "std_diff": std_diff
        }
    except Exception:
        return {"ela_score": 10.0, "indicators": [], "max_diff": 0, "std_diff": 0}
