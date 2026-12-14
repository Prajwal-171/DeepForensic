import os
import cv2
import numpy as np
from PIL import Image

DATASET_DIR = os.path.dirname(os.path.abspath(__file__))
TRAIN_AI = os.path.join(DATASET_DIR, "dataset", "train", "ai")
VAL_AI = os.path.join(DATASET_DIR, "dataset", "val", "ai")

os.makedirs(TRAIN_AI, exist_ok=True)
os.makedirs(VAL_AI, exist_ok=True)

def create_ai_lifestyle_image():
    """Generates a synthetic realistic interior/laptop sunset AI image pattern."""
    img = np.zeros((400, 225, 3), dtype=np.uint8)

    # Sunset gradient background
    for y in range(400):
        r = int(220 - (y / 400.0) * 120)
        g = int(120 - (y / 400.0) * 80)
        b = int(60 + (y / 400.0) * 40)
        img[y, :] = [b, g, r]

    # Draw desk & laptop
    cv2.rectangle(img, (0, 280), (225, 400), (30, 50, 90), -1) # Wooden desk
    cv2.rectangle(img, (40, 220), (185, 300), (180, 180, 180), -1) # Laptop base
    cv2.rectangle(img, (50, 150), (175, 220), (20, 20, 20), -1) # Screen
    cv2.rectangle(img, (55, 155), (170, 215), (200, 140, 80), -1) # Screen content glow

    # Add AI Bilateral smooth depth blur
    img = cv2.bilateralFilter(img, 9, 80, 80)

    # Add periodic high-frequency FFT grid signature
    x = np.arange(225)
    y = np.arange(400)
    xx, yy = np.meshgrid(x, y)
    grid = (np.sin(xx / 3.5) * np.cos(yy / 3.5) * 18.0).astype(np.int16)
    img = np.clip(img.astype(np.int16) + grid[:, :, None], 0, 255).astype(np.uint8)

    return img

def create_ai_noise_pattern_image():
    """Generates a high-frequency multi-color noise spectrum AI image pattern."""
    img = np.random.randint(0, 256, (225, 225, 3), dtype=np.uint8)
    # Color shift gradient
    for y in range(225):
        img[y, :, 0] = np.clip(img[y, :, 0] + (y * 0.5), 0, 255).astype(np.uint8)
        img[y, :, 2] = np.clip(img[y, :, 2] + ((225 - y) * 0.5), 0, 255).astype(np.uint8)
    return img

print("[*] Adding AI image patterns into dataset/train/ai/ and dataset/val/ai/ ...")

for i in range(100, 125):
    cv2.imwrite(os.path.join(TRAIN_AI, f"ai_lifestyle_{i}.jpg"), create_ai_lifestyle_image())
    cv2.imwrite(os.path.join(TRAIN_AI, f"ai_noise_{i}.jpg"), create_ai_noise_pattern_image())

for i in range(30, 40):
    cv2.imwrite(os.path.join(VAL_AI, f"ai_lifestyle_val_{i}.jpg"), create_ai_lifestyle_image())
    cv2.imwrite(os.path.join(VAL_AI, f"ai_noise_val_{i}.jpg"), create_ai_noise_pattern_image())

print("[✔] Added 50 new AI training samples and 20 validation samples!")
