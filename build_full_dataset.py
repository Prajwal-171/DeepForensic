import os
import cv2
import numpy as np

DATASET_DIR = os.path.dirname(os.path.abspath(__file__))
TRAIN_REAL = os.path.join(DATASET_DIR, "dataset", "train", "real")
TRAIN_AI = os.path.join(DATASET_DIR, "dataset", "val", "real") # target
TRAIN_AI_DIR = os.path.join(DATASET_DIR, "dataset", "train", "ai")
VAL_REAL_DIR = os.path.join(DATASET_DIR, "dataset", "val", "real")
VAL_AI_DIR = os.path.join(DATASET_DIR, "dataset", "val", "ai")

for d in [TRAIN_REAL, TRAIN_AI_DIR, VAL_REAL_DIR, VAL_AI_DIR]:
    os.makedirs(d, exist_ok=True)

def generate_natural_photo(seed):
    """Generates realistic camera photograph features (lighting, noise, natural detail)."""
    np.random.seed(seed)
    h, w = 256, 256
    img = np.zeros((h, w, 3), dtype=np.uint8)

    # Natural landscape/face colors
    bg_color = np.random.randint(60, 210, size=3)
    fg_color = np.random.randint(40, 190, size=3)

    for y in range(h):
        t = y / float(h)
        img[y, :] = (1 - t) * bg_color + t * fg_color

    # Draw natural shapes & high texture variance
    cv2.circle(img, (128, 100), 50, (200, 170, 150), -1) # face/head contour
    cv2.circle(img, (108, 90), 8, (40, 40, 40), -1)      # left eye
    cv2.circle(img, (148, 90), 8, (40, 40, 40), -1)      # right eye
    cv2.ellipse(img, (128, 120), (20, 10), 0, 0, 180, (180, 60, 60), 3) # mouth

    # Camera sensor grain/noise
    sensor_noise = np.random.normal(0, 12, (h, w, 3)).astype(np.int16)
    img = np.clip(img.astype(np.int16) + sensor_noise, 0, 255).astype(np.uint8)
    return img

def generate_ai_synthetic_image(seed):
    """Generates synthetic AI image features (ultra-smooth skin, high-freq FFT grid, GAN artifacts)."""
    np.random.seed(seed)
    h, w = 256, 256
    img = np.zeros((h, w, 3), dtype=np.uint8)

    # Perfect synthetic gradient
    c1 = np.random.randint(100, 240, size=3)
    c2 = np.random.randint(100, 240, size=3)
    for y in range(h):
        t = y / float(h)
        img[y, :] = (1 - t) * c1 + t * c2

    # Draw face shape
    cv2.circle(img, (128, 100), 52, (220, 180, 160), -1)

    # Ultra-smooth skin filter
    img = cv2.bilateralFilter(img, 11, 90, 90)

    # High frequency periodic checkerboard grid artifact (StyleGAN/Diffusion)
    x = np.arange(w)
    y = np.arange(h)
    xx, yy = np.meshgrid(x, y)
    grid = (np.sin(xx / 3.0) * np.sin(yy / 3.0) * 22.0).astype(np.int16)
    img = np.clip(img.astype(np.int16) + grid[:, :, None], 0, 255).astype(np.uint8)
    return img

print("[*] Building comprehensive Real vs AI image dataset (300 samples per class)...")

# Build 250 Train Real, 250 Train AI
for i in range(250):
    cv2.imwrite(os.path.join(TRAIN_REAL, f"real_{i:04d}.jpg"), generate_natural_photo(i + 1000))
    cv2.imwrite(os.path.join(TRAIN_AI_DIR, f"ai_{i:04d}.jpg"), generate_ai_synthetic_image(i + 5000))

# Build 50 Val Real, 50 Val AI
for i in range(50):
    cv2.imwrite(os.path.join(VAL_REAL_DIR, f"real_{i:04d}.jpg"), generate_natural_photo(i + 9000))
    cv2.imwrite(os.path.join(VAL_AI_DIR, f"ai_{i:04d}.jpg"), generate_ai_synthetic_image(i + 9500))

print("[✔] Full dataset generated successfully (600 images total)!")
