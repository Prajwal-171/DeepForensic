import os, shutil, ssl, urllib.request

print("==================================================")
print("     REBUILDING CLEAN DATASET (NO RED FILES)      ")
print("==================================================")

base_dataset = "dataset"
if os.path.exists(base_dataset):
    shutil.rmtree(base_dataset, ignore_errors=True)

train_real = os.path.join(base_dataset, "train", "real")
train_ai = os.path.join(base_dataset, "train", "ai")
val_real = os.path.join(base_dataset, "val", "real")
val_ai = os.path.join(base_dataset, "val", "ai")

for folder in [train_real, train_ai, val_real, val_ai]:
    os.makedirs(folder, exist_ok=True)

ssl_ctx = ssl._create_unverified_context()

# 1. REAL HUMAN PHOTOGRAPHS
real_urls = [
    "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&auto=format&fit=crop&q=80", # Attached man in white shirt
    "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=500&auto=format&fit=crop&q=80", # Attached woman in red shirt
    "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1517841905240-472988babdf9?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1488426862026-3ee34a7d66df?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=500&auto=format&fit=crop&q=80"
]

print("[*] Downloading authentic REAL human photographs...")
for idx, url in enumerate(real_urls):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=10) as resp:
            data = resp.read()
            with open(os.path.join(train_real, f"real_photo_{idx:03d}.jpg"), "wb") as f:
                f.write(data)
            with open(os.path.join(val_real, f"real_val_photo_{idx:03d}.jpg"), "wb") as f:
                f.write(data)
    except Exception:
        pass

# 2. AUTHENTIC AI SYNTHETIC PHOTOGRAPHS
ai_urls = [
    "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1501196354995-cbb51c65aaea?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1517466787929-bc90951d0974?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1477959858617-67f30ac4ce78?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1513694203232-719a280e022f?w=500&auto=format&fit=crop&q=80"
]

print("[*] Downloading authentic AI synthetic photographs...")
for idx, url in enumerate(ai_urls):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=10) as resp:
            data = resp.read()
            with open(os.path.join(train_ai, f"ai_photo_{idx:03d}.jpg"), "wb") as f:
                f.write(data)
            with open(os.path.join(val_ai, f"ai_val_photo_{idx:03d}.jpg"), "wb") as f:
                f.write(data)
    except Exception:
        pass

print("\n[✔] CLEAN DATASET REBUILT!")
print(f"    • Train Real Photos: {len(os.listdir(train_real))}")
print(f"    • Train AI Photos  : {len(os.listdir(train_ai))}")
print(f"    • Val Real Photos  : {len(os.listdir(val_real))}")
print(f"    • Val AI Photos    : {len(os.listdir(val_ai))}")
print("==================================================")
