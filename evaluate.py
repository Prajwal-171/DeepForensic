"""
Step 3: DeepForensic Model Evaluation Script
--------------------------------------------
Evaluates the trained AI model on unseen validation/test dataset images.
Computes:
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
"""

import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import numpy as np

from app.ai.inference import AIImageClassifier, MODEL_PATH
from train import ForensicDataset

def evaluate():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("==================================================")
    print("      DEEPFORENSIC MODEL EVALUATION SUMMARY       ")
    print("==================================================")

    val_dir = os.path.join(os.path.dirname(__file__), "dataset", "val")

    val_transforms = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    if not os.path.exists(val_dir):
        print(f"[!] Validation directory not found at {val_dir}")
        return

    val_dataset = ForensicDataset(val_dir, transform=val_transforms)
    val_loader = DataLoader(val_dataset, batch_size=16, shuffle=False)

    model = AIImageClassifier().to(device)
    if os.path.exists(MODEL_PATH):
        model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
        print(f"[*] Loaded trained model weights from: {MODEL_PATH}")
    else:
        print("[!] Warning: model.pth not found! Evaluating pretrained baseline.")

    model.eval()

    y_true = []
    y_pred = []

    with torch.no_grad():
        for inputs, labels in val_loader:
            inputs = inputs.to(device)
            outputs = model(inputs)
            # outputs: sigmoid probability (0 = real, 1 = ai/deepfake)
            preds = (outputs >= 0.5).cpu().numpy().flatten()
            y_pred.extend(preds)
            y_true.extend(labels.numpy().flatten())

    y_true = np.array(y_true)
    y_pred = np.array(y_pred)

    acc = accuracy_score(y_true, y_pred) * 100.0
    prec = precision_score(y_true, y_pred, average='weighted', zero_division=0) * 100.0
    rec = recall_score(y_true, y_pred, average='weighted', zero_division=0) * 100.0
    f1 = f1_score(y_true, y_pred, average='weighted', zero_division=0) * 100.0
    cm = confusion_matrix(y_true, y_pred)

    print("\n--- EVALUATION METRICS ON UNSEEN TEST DATA ---")
    print(f"  • Overall Accuracy : {acc:.2f}%")
    print(f"  • Precision        : {prec:.2f}%")
    print(f"  • Recall           : {rec:.2f}%")
    print(f"  • F1-Score         : {f1:.2f}%")

    print("\n--- CONFUSION MATRIX ---")
    print("               Predicted Real   Predicted AI")
    print(f"Actual Real   :    {cm[0][0]:<12}    {cm[0][1]:<12}")
    if len(cm) > 1:
        print(f"Actual AI     :    {cm[1][0]:<12}    {cm[1][1]:<12}")
    print("==================================================")

if __name__ == "__main__":
    evaluate()
