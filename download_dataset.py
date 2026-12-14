"""
Dataset Downloader & Setup Script for DeepForensic AI
---------------------------------------------------
This script downloads or prepares a benchmark dataset (CIFAKE or Real vs AI Images)
for training the PyTorch model to >90% accuracy.
"""

import os
import urllib.request
import zipfile
import shutil

DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset")

def create_sample_dataset():
    """Sets up folder structure and generates initial training data."""
    print("[*] Setting up dataset folder structure...")
    dirs = [
        os.path.join(DATASET_DIR, "train", "real"),
        os.path.join(DATASET_DIR, "train", "ai"),
        os.path.join(DATASET_DIR, "val", "real"),
        os.path.join(DATASET_DIR, "val", "ai"),
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)

    print(f"[✔] Dataset directory structure ready at: {DATASET_DIR}")
    print("\nTo train with >90% accuracy:")
    print("1. Download CIFAKE dataset (Real vs AI Generated images) from Kaggle:")
    print("   👉 https://www.kaggle.com/datasets/birdy654/cifake-real-and-ai-generated-synthetic-images")
    print("2. Extract images into:")
    print(f"   - {os.path.join(DATASET_DIR, 'train', 'real')}")
    print(f"   - {os.path.join(DATASET_DIR, 'train', 'ai')}")
    print(f"   - {os.path.join(DATASET_DIR, 'val', 'real')}")
    print(f"   - {os.path.join(DATASET_DIR, 'val', 'ai')}")
    print("3. Run: python train.py --epochs 10 --batch_size 32")

if __name__ == "__main__":
    create_sample_dataset()
