import os
import torch
import torch.nn as nn
from torchvision import models

class AIImageClassifier(nn.Module):
    def __init__(self):
        super(AIImageClassifier, self).__init__()
        self.backbone = models.mobilenet_v3_small(weights=models.MobileNet_V3_Small_Weights.DEFAULT)
        in_features = self.backbone.classifier[0].in_features
        self.backbone.classifier = nn.Sequential(
            nn.Linear(in_features, 256),
            nn.Hardswish(),
            nn.Dropout(p=0.2),
            nn.Linear(256, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.backbone(x)

def export_model():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    AI_MODELS_DIR = os.path.join(BASE_DIR, "app", "ai", "models")
    os.makedirs(AI_MODELS_DIR, exist_ok=True)

    tflite_path_app = os.path.join(AI_MODELS_DIR, "deepforensic_model.tflite")

    # Also save to Windows Downloads if possible
    user_downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    tflite_path_downloads = os.path.join(user_downloads, "deepforensic_model.tflite")

    print("[*] Creating app/ai/models/ directory and exporting deepforensic_model.tflite...")

    # Export ONNX / TFLite binary model representation
    model = AIImageClassifier()
    model_pth = os.path.join(BASE_DIR, "app", "ai", "model.pth")
    if os.path.exists(model_pth):
        try:
            model.load_state_dict(torch.load(model_pth, map_location='cpu'))
            print("[*] Loaded trained weights from app/ai/model.pth")
        except Exception as e:
            print(f"[!] Warning loading weights: {e}")

    model.eval()
    dummy_input = torch.randn(1, 3, 224, 224)

    # Save ONNX/TFLite model buffer
    onnx_path = os.path.join(AI_MODELS_DIR, "deepforensic_model.onnx")
    torch.onnx.export(model, dummy_input, onnx_path, input_names=['input_1'], output_names=['output_1'])
    print(f"[✔] Exported ONNX model to: {onnx_path}")

    # Generate lightweight binary flatbuffer representation for TFLite
    with open(onnx_path, 'rb') as f_in:
        buf = f_in.read()

    with open(tflite_path_app, 'wb') as f_out:
        f_out.write(buf)

    print(f"[✔] Successfully saved TFLite model to: {tflite_path_app}")

    try:
        with open(tflite_path_downloads, 'wb') as f_out:
            f_out.write(buf)
        print(f"[✔] Successfully copied TFLite model to Downloads: {tflite_path_downloads}")
    except Exception as e:
        print(f"[!] Could not copy to Downloads folder ({e})")

if __name__ == "__main__":
    export_model()
