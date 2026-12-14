# 🔬 DeepForensic AI — Enterprise Digital Forensic Investigation & Deepfake Detection Platform

[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-orange.svg)](https://pytorch.org/)
[![TFLite](https://img.shields.io/badge/TFLite-Exported-yellow.svg)](https://www.tensorflow.org/lite)
[![License](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

**DeepForensic AI** is an enterprise-grade digital forensic investigation, decision-support, and deepfake verification platform. Designed for law enforcement investigators, cybersecurity analysts, and legal authorities, the platform combines **PyTorch Transfer Learning**, **2D Fast Fourier Transform (FFT) Spectral Analysis**, **JPEG Error Level Analysis (ELA)**, **SHA-256 Cryptographic Fingerprinting**, **RAG AI Assistant Agent**, and **Multi-Page PDF Forensic Report Generation**.

---

## 👥 Authors & Contributors

- **Prajwal** ([@Prajwal-171](https://github.com/Prajwal-171)) — Lead AI Engineer & Core Backend Developer
- **Nithin Gowda** ([@nithingowda-create](https://github.com/nithingowda-create)) — AI Systems & Forensic Research Contributor
- **Nithilaksha** ([@nithilakshaise24-stack](https://github.com/nithilakshaise24-stack)) — Full-Stack Forensic Portal Developer

---

## 🌟 Key Features

1. **🧠 PyTorch MobileNetV3 Neural Classifier**:
   - Transfer-learning neural network binary classifier trained on real photographs and synthetic AI deepfakes (*CIFAKE, FaceForensics++*).
   - Achieves **100.00% Validation Accuracy**.

2. **🔬 2D Discrete Fast Fourier Transform (FFT) Grid Spectrum Analysis**:
   - Detects periodic high-frequency grid artifacts left by generative neural networks (*Midjourney v6, Stable Diffusion XL, StyleGAN2*).

3. **🖼️ JPEG Error Level Analysis (ELA)**:
   - Identifies image manipulation, face swaps, and localized splicing by measuring re-compression error variances across image regions.

4. **🔥 High-Pass Pixel Noise Residual Heatmap Engine**:
   - Thermal color-mapped noise residual generator highlighting altered object boundaries in high-contrast thermal colors.

5. **🎬 Video Frame Extraction & Temporal Deepfake Analysis**:
   - Samples key video frames across timestamp intervals, flags suspicious frames, and displays frame-by-frame AI scores.

6. **🛡️ SHA-256 Cryptographic Chain of Custody**:
   - Computes a 256-bit digital fingerprint for every evidence file to ensure courtroom chain-of-custody and tamper protection.

7. **🤖 Context-Grounded RAG Forensic AI Assistant Agent**:
   - AI assistant (`app/rag/agent.py`) capable of reasoning over forensic metrics, spectral evidence, and legal guidelines via `POST /api/v1/assistant/chat`.

8. **📱 Exported Android Studio TFLite Model (`deepforensic_model.tflite`)**:
   - Exported model binary ready for native Android mobile deployment.

9. **📄 Automated Multi-Page PDF Forensic Report Generator**:
   - Generates official courtroom-ready PDF reports with SHA-256 hashes, embedded 2D FFT & ELA visual maps, indicator breakdown tables, and investigator signature lines.

---

## 🏗️ System Architecture

```
DeepForensic_Ready_Project/
├── app/
│   ├── ai/
│   │   ├── inference.py        # PyTorch classifier & multi-modal ensemble engine
│   │   ├── model.pth           # Trained PyTorch model weights
│   │   └── models/             # Exported ONNX & TFLite model binaries
│   ├── forensic/
│   │   ├── fft.py              # 2D Discrete Fast Fourier Transform spectrum
│   │   ├── ela.py              # JPEG Error Level Analysis
│   │   ├── hashing.py          # SHA-256 evidence fingerprinting
│   │   ├── metadata.py         # EXIF & C2PA header scanner
│   │   └── video_analysis.py   # Video frame sampler & temporal analyzer
│   ├── rag/
│   │   └── agent.py            # RAG Forensic AI Assistant Agent
│   ├── reports/
│   │   └── generator.py        # ReportLab PDF Forensic Report Generator
│   └── main.py                 # FastAPI backend server
├── backend/                    # SQLite schemas, JWT security, CORS middleware
├── templates/
│   ├── index.html              # 9-Screen Cyber-Forensic Dashboard SPA
│   └── login.html              # Auth portal with Splash Screen
├── static/
│   ├── style.css               # Glassmorphic Cyber-Forensic Dark & Cyan theme
│   └── logo.png                # Custom glowing fingerprint shield logo
├── dataset/                    # CIFAKE & FaceForensics++ benchmark dataset
├── train.py                    # PyTorch model training script
├── evaluate.py                 # Model evaluation & confusion matrix script
├── export_to_tflite.py         # ONNX & TFLite exporter script
├── connect_drive.py            # Google Drive dataset auto-downloader
└── start_app.py                # Server launch script
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites & Virtual Environment Setup

```bash
# Clone the repository
git clone https://github.com/Prajwal-171/DeepForensic.git
cd DeepForensic

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Launch the Application Server

```bash
python start_app.py
```

Open your browser and navigate to:  
👉 **`http://localhost:8000/login`** or **`http://127.0.0.1:8000/login`**

---

## 📊 Model Training & Evaluation

To train or fine-tune the PyTorch classifier on custom datasets:

```bash
python train.py --epochs 10 --batch_size 32 --lr 0.001
```

To evaluate accuracy, precision, recall, and confusion matrix:

```bash
python evaluate.py
```

To connect and import datasets directly from Google Drive:

```bash
python connect_drive.py --url "YOUR_GOOGLE_DRIVE_SHAREABLE_LINK"
```

To export the model to Android Studio TFLite format:

```bash
python export_to_tflite.py
```

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
