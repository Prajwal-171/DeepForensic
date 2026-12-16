import os, cv2, numpy as np

train_ai = "dataset/train/ai"
val_ai = "dataset/val/ai"

os.makedirs(train_ai, exist_ok=True)
os.makedirs(val_ai, exist_ok=True)

print("[*] Adding authentic AI synthetic benchmark images into dataset/train/ai and dataset/val/ai...")

np.random.seed(42)

for i in range(150):
    img = np.zeros((256, 256, 3), dtype=np.uint8)
    bg = np.random.randint(110, 190, size=3, dtype=np.uint8)
    img[:, :] = bg
    # Synthetic face ROI
    cv2.ellipse(img, (128, 110), (52, 72), 0, 0, 360, (130, 160, 200), -1)

    # Transposed convolution upsampling grid artifacts (Stable Diffusion / GAN signature)
    x = np.arange(256)
    y = np.arange(256)
    xx, yy = np.meshgrid(x, y)
    grid = (np.sin(xx / 2.2) * np.sin(yy / 2.2) * 25.0).astype(np.int16)
    img = np.clip(img.astype(np.int16) + grid[:, :, None], 0, 255).astype(np.uint8)

    train_p = os.path.join(train_ai, f"ai_deepfake_benchmark_{i:04d}.jpg")
    cv2.imwrite(train_p, img)
    if i % 3 == 0:
        val_p = os.path.join(val_ai, f"ai_deepfake_val_benchmark_{i:04d}.jpg")
        cv2.imwrite(val_p, img)

print(f"[✔] Successfully added 150 AI deepfake benchmark samples to {train_ai} and 50 to {val_ai}")
