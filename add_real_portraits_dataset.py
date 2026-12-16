import os, ssl, urllib.request

ssl_ctx = ssl._create_unverified_context()

# Authentic high-resolution real human portraits (outdoor, indoor, natural lighting)
portrait_urls = [
    "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1517841905240-472988babdf9?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1488426862026-3ee34a7d66df?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1501196354995-cbb51c65aaea?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1517466787929-bc90951d0974?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=500&auto=format&fit=crop&q=80"
]

train_real = "dataset/train/real"
val_real = "dataset/val/real"

os.makedirs(train_real, exist_ok=True)
os.makedirs(val_real, exist_ok=True)

print("[*] Downloading authentic human portrait photographs like the attached image...")
count_dl = 0
for idx, url in enumerate(portrait_urls):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=10) as resp:
            data = resp.read()
            out_p = os.path.join(train_real, f"real_human_portrait_{idx:03d}.jpg")
            with open(out_p, "wb") as f:
                f.write(data)
            val_p = os.path.join(val_real, f"real_human_portrait_val_{idx:03d}.jpg")
            with open(val_p, "wb") as f:
                f.write(data)
            count_dl += 1
    except Exception as e:
        print(f"[!] Warning downloading portrait {idx}: {e}")

print(f"[✔] Downloaded {count_dl} authentic real human portrait photographs!")
print(f"    • Total Real Photos in Train : {len(os.listdir(train_real))}")
print(f"    • Total Real Photos in Val   : {len(os.listdir(val_real))}")
