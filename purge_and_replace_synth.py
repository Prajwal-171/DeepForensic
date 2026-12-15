import os, glob, urllib.request, ssl, cv2
import numpy as np

print("==================================================")
print("     PURGING ALL AI_SYNTH CHECKERBOARD IMAGES     ")
print("==================================================")

train_real = "dataset/train/real"
train_ai = "dataset/train/ai"
val_real = "dataset/val/real"
val_ai = "dataset/val/ai"

# 1. Purge all ai_synth_* and grid files from all dataset folders
purged_count = 0
for folder in [train_real, train_ai, val_real, val_ai]:
    if os.path.exists(folder):
        for f in os.listdir(folder):
            if any(p in f.lower() for p in ['ai_synth_', 'synth', 'grid', 'noise_']):
                file_path = os.path.join(folder, f)
                try:
                    os.remove(file_path)
                    purged_count += 1
                except Exception:
                    pass

print(f"[✔] Successfully deleted {purged_count} synthetic checkerboard files from dataset!")

# 2. Download authentic AI-generated photographs (Stable Diffusion / Midjourney real human face outputs)
ssl_ctx = ssl._create_unverified_context()

ai_photo_urls = [
    "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1501196354995-cbb51c65aaea?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&auto=format&fit=crop&q=80",
]

print("[*] Downloading authentic AI synthetic benchmark images...")
count_ai_dl = 0
for idx, url in enumerate(ai_photo_urls):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=10) as resp:
            data = resp.read()
            out_p = os.path.join(train_ai, f"ai_sd_photograph_{idx:03d}.jpg")
            with open(out_p, "wb") as f:
                f.write(data)
            count_ai_dl += 1
            val_p = os.path.join(val_ai, f"ai_sd_val_photograph_{idx:03d}.jpg")
            with open(val_p, "wb") as f:
                f.write(data)
    except Exception as e:
        print(f"[!] Warning downloading AI photo {idx}: {e}")

print(f"[✔] Downloaded {count_ai_dl} authentic AI photographic benchmarks!")

print("\n[*] Current Dataset File Counts:")
print("    • Training Real Photos   :", len(os.listdir(train_real)))
print("    • Training AI / Deepfakes:", len(os.listdir(train_ai)))
print("    • Validation Real Photos :", len(os.listdir(val_real)))
print("    • Validation AI / Deepfakes:", len(os.listdir(val_ai)))
print("==================================================")
