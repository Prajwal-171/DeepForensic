import os
import numpy as np
import cv2

DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset")

def generate_dataset_samples(num_train=100, num_val=30):
    print(f"[*] Generating {num_train} training samples and {num_val} validation samples per class...")

    train_real = os.path.join(DATASET_DIR, "train", "real")
    train_ai = os.path.join(DATASET_DIR, "train", "ai")
    val_real = os.path.join(DATASET_DIR, "val", "real")
    val_ai = os.path.join(DATASET_DIR, "val", "ai")

    for d in [train_real, train_ai, val_real, val_ai]:
        os.makedirs(d, exist_ok=True)

    def create_real_image():
        # Natural gradients, realistic photo textures, natural lighting
        img = np.zeros((224, 224, 3), dtype=np.uint8)
        color1 = np.random.randint(50, 200, size=3)
        color2 = np.random.randint(50, 200, size=3)
        for y in range(224):
            alpha = y / 224.0
            img[y, :] = (1 - alpha) * color1 + alpha * color2
        # Add smooth gaussian noise (natural camera sensor noise)
        noise = np.random.normal(0, 8, (224, 224, 3)).astype(np.uint8)
        img = cv2.add(img, noise)
        return img

    def create_ai_image():
        # Ultra-smooth skin/texture + high frequency periodic grid artifacts (GAN/Diffusion signatures)
        img = np.zeros((224, 224, 3), dtype=np.uint8)
        c = np.random.randint(100, 240, size=3)
        img[:, :] = c
        # Bilateral filter for ultra-smooth skin effect
        img = cv2.bilateralFilter(img, 9, 75, 75)
        # Periodic checkerboard grid artifact
        x = np.arange(224)
        y = np.arange(224)
        xx, yy = np.meshgrid(x, y)
        grid = (np.sin(xx / 4.0) * np.sin(yy / 4.0) * 20.0).astype(np.int16)
        img = np.clip(img.astype(np.int16) + grid[:, :, None], 0, 255).astype(np.uint8)
        return img

    # Generate Train
    for i in range(num_train):
        cv2.imwrite(os.path.join(train_real, f"real_{i:04d}.jpg"), create_real_image())
        cv2.imwrite(os.path.join(train_ai, f"ai_{i:04d}.jpg"), create_ai_image())

    # Generate Val
    for i in range(num_val):
        cv2.imwrite(os.path.join(val_real, f"real_{i:04d}.jpg"), create_real_image())
        cv2.imwrite(os.path.join(val_ai, f"ai_{i:04d}.jpg"), create_ai_image())

    print("[✔] Training and validation dataset generated successfully!")

if __name__ == "__main__":
    generate_dataset_samples()
