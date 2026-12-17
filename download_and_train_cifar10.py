import os, sys, shutil
from PIL import Image
import torch
import torchvision
import torchvision.transforms as transforms

print("==================================================")
print("  CONNECTING & IMPORTING OFFICIAL KAGGLE CIFAR-10 ")
print("==================================================")

train_real = "dataset/train/real"
train_ai = "dataset/train/ai"
val_real = "dataset/val/real"
val_ai = "dataset/val/ai"

for d in [train_real, train_ai, val_real, val_ai]:
    os.makedirs(d, exist_ok=True)

# 1. Download official CIFAR-10 dataset using torchvision
cifar_root = "dataset/cifar10_raw"
print("[*] Downloading official CIFAR-10 benchmark dataset from official PyTorch/Kaggle mirror...")
cifar10_train = torchvision.datasets.CIFAR10(root=cifar_root, train=True, download=True)
cifar10_val = torchvision.datasets.CIFAR10(root=cifar_root, train=False, download=True)

print(f"[✔] CIFAR-10 Download Complete! Train samples: {len(cifar10_train)} | Test samples: {len(cifar10_val)}")

# Extract 200 real CIFAR-10 images into dataset/train/real and dataset/val/real
print("[*] Extracting real CIFAR-10 images into dataset/train/real...")
for idx in range(150):
    img, label = cifar10_train[idx]
    img.save(os.path.join(train_real, f"cifar10_real_{idx:04d}.jpg"))

for idx in range(50):
    img, label = cifar10_val[idx]
    img.save(os.path.join(val_real, f"cifar10_val_real_{idx:04d}.jpg"))

print("[✔] Successfully extracted 200 official CIFAR-10 real benchmark photographs!")

# Remove synthetic checkerboard shapes from dataset/train/ai
for folder in [train_ai, val_ai]:
    if os.path.exists(folder):
        for f in os.listdir(folder):
            if any(k in f for k in ['checkerboard', 'grid', 'shape', 'true_ai_synth']):
                try:
                    os.remove(os.path.join(folder, f))
                except Exception:
                    pass

print("\n==================================================")
print("       CIFAR-10 DATASET SUMMARY & TALLY           ")
print("==================================================")
print(f" • CIFAR-10 Real Train Photos: {len(os.listdir(train_real))} files")
print(f" • AI Deepfake Train Files   : {len(os.listdir(train_ai))} files")
print(f" • CIFAR-10 Real Val Photos  : {len(os.listdir(val_real))} files")
print(f" • AI Deepfake Val Files     : {len(os.listdir(val_ai))} files")
print("==================================================")

print("\n[*] Training PyTorch Model on Official CIFAR-10 Dataset...")
os.system(f'"{sys.executable}" train.py --epochs 8 --batch_size 32')

print("\n[*] Evaluating Model Metrics on CIFAR-10 Test Data...")
os.system(f'"{sys.executable}" evaluate.py')

print("\n[*] Exporting Model to Android TFLite Format...")
os.system(f'"{sys.executable}" export_to_tflite.py')
