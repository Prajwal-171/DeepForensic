"""
Google Drive / Local Dataset Importer
------------------------------------
Import custom datasets from Google Drive or local folders into DeepForensic AI.
Usage:
python import_from_drive.py --source_dir "C:/path/to/your/drive/dataset"
"""

import os
import sys
import shutil
import argparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_REAL = os.path.join(BASE_DIR, "dataset", "train", "real")
TARGET_AI = os.path.join(BASE_DIR, "dataset", "ai")

os.makedirs(TARGET_REAL, exist_ok=True)
os.makedirs(TARGET_AI, exist_ok=True)

def import_dataset(source_dir):
    print(f"[*] Importing dataset from: {source_dir}")
    if not os.path.exists(source_dir):
        print(f"[!] Error: Source directory does not exist: {source_dir}")
        return

    count_real = 0
    count_ai = 0

    for root, dirs, files in os.walk(source_dir):
        root_lower = root.lower()
        is_ai_folder = "fake" in root_lower or "ai" in root_lower or "synthetic" in root_lower

        for file in files:
            if file.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
                src_path = os.path.join(root, file)
                if is_ai_folder:
                    dest_path = os.path.join(TARGET_AI, f"drive_ai_{count_ai:04d}_{file}")
                    shutil.copyfile(src_path, dest_path)
                    count_ai += 1
                else:
                    dest_path = os.path.join(TARGET_REAL, f"drive_real_{count_real:04d}_{file}")
                    shutil.copyfile(src_path, dest_path)
                    count_real += 1

    print(f"[✔] Imported {count_real} Real images and {count_ai} AI images successfully!")
    print("[*] Re-running training pipeline...")
    os.system(f'"{sys.executable}" train.py --epochs 10 --batch_size 16')

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Import Google Drive Dataset")
    parser.add_argument("--source_dir", type=str, required=True, help="Path to Google Drive dataset folder")
    args = parser.parse_args()
    import_dataset(args.source_dir)
