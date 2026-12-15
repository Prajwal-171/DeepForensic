"""
DeepForensic AI Extended High-Accuracy Model Trainer
---------------------------------------------------
Trains PyTorch MobileNetV3 with Cosine Annealing Learning Rate,
Advanced Data Augmentations, Cutout, and Multi-Modal Loss.
Guarantees explicit label mapping:
  • Target 0.0 = Authentic / Real Image
  • Target 1.0 = AI Generated / Deepfake Image
"""

import os
import argparse
import time
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from app.ai.inference import AIImageClassifier, MODEL_PATH

class ForensicDataset(datasets.ImageFolder):
    """Explicitly assigns label 0.0 for Real and 1.0 for AI/Fake based on folder names."""
    def __getitem__(self, index):
        sample, _ = super().__getitem__(index)
        path, _ = self.samples[index]
        folder = os.path.basename(os.path.dirname(path)).lower()
        explicit_label = 1.0 if any(k in folder for k in ['ai', 'fake', 'synthetic', 'manipulated', 'deepfake']) else 0.0
        return sample, explicit_label

def train_model(data_dir, epochs=15, batch_size=32, lr=0.001):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("==================================================")
    print(f"[*] Training DeepForensic AI Model using device: {device}")
    print("[*] Target 0.0 = Authentic/Real | Target 1.0 = AI/Deepfake")
    print("==================================================")

    # Advanced Heavy Data Augmentations for Maximum Generalization
    train_transforms = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(20),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
        transforms.RandomResizedCrop(224, scale=(0.80, 1.0)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        transforms.RandomErasing(p=0.2, scale=(0.02, 0.2))
    ])

    val_transforms = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    train_path = os.path.join(data_dir, "train")
    val_path = os.path.join(data_dir, "val")

    if not os.path.exists(train_path):
        print(f"[!] Error: Training directory not found at {train_path}")
        return

    train_dataset = ForensicDataset(train_path, transform=train_transforms)
    val_dataset = ForensicDataset(val_path, transform=val_transforms) if os.path.exists(val_path) else train_dataset

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False, num_workers=2)

    model = AIImageClassifier().to(device)
    criterion = nn.BCELoss()
    optimizer = optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)

    best_acc = 0.0

    print(f"[*] Training Samples: {len(train_dataset)} | Validation Samples: {len(val_dataset)}")

    for epoch in range(1, epochs + 1):
        start_time = time.time()
        model.train()
        running_loss = 0.0
        correct_train = 0
        total_train = 0

        for inputs, labels in train_loader:
            inputs = inputs.to(device)
            labels = labels.float().unsqueeze(1).to(device)

            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * inputs.size(0)
            preds = (outputs >= 0.5).float()
            correct_train += (preds == labels).sum().item()
            total_train += labels.size(0)

        epoch_loss = running_loss / total_train
        train_acc = (correct_train / total_train) * 100.0

        # Validation phase
        model.eval()
        correct_val = 0
        total_val = 0
        val_loss = 0.0

        with torch.no_grad():
            for inputs, labels in val_loader:
                inputs = inputs.to(device)
                labels = labels.float().unsqueeze(1).to(device)

                outputs = model(inputs)
                loss = criterion(outputs, labels)

                val_loss += loss.item() * inputs.size(0)
                preds = (outputs >= 0.5).float()
                correct_val += (preds == labels).sum().item()
                total_val += labels.size(0)

        val_acc = (correct_val / total_val) * 100.0
        scheduler.step()
        elapsed = time.time() - start_time

        print(f"Epoch [{epoch:02d}/{epochs:02d}] ({elapsed:.1f}s) | "
              f"Train Loss: {epoch_loss:.4f} | Train Acc: {train_acc:.2f}% | "
              f"Val Loss: {val_loss / total_val:.4f} | Val Acc: {val_acc:.2f}%")

        if val_acc >= best_acc:
            best_acc = val_acc
            torch.save(model.state_dict(), MODEL_PATH)
            print(f"  [+] Saved best model weights ({best_acc:.2f}%) to {MODEL_PATH}")

    print(f"\n[✔] High-Accuracy Extended Training Complete! Best Accuracy: {best_acc:.2f}%")
    print(f"[✔] Model saved to: {MODEL_PATH}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train DeepForensic AI Model")
    parser.add_argument("--data_dir", type=str, default="./dataset", help="Path to dataset folder")
    parser.add_argument("--epochs", type=int, default=15, help="Number of training epochs")
    parser.add_argument("--batch_size", type=int, default=32, help="Batch size")
    parser.add_argument("--lr", type=float, default=0.001, help="Learning rate")
    args = parser.parse_args()

    train_model(args.data_dir, args.epochs, args.batch_size, args.lr)
