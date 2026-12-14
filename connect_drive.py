"""
Google Drive Live Dataset Connection Script
-------------------------------------------
Downloads dataset directly from a Google Drive shareable link / folder,
extracts real and fake images, and trains the DeepForensic PyTorch model.

Usage:
python connect_drive.py --url "YOUR_GOOGLE_DRIVE_SHAREABLE_LINK"
"""

import os
import sys
import argparse
import zipfile
import shutil
import re
import gdown

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_REAL = os.path.join(BASE_DIR, "dataset", "train", "real")
TARGET_AI = os.path.join(BASE_DIR, "dataset", "train", "ai")
TEMP_DOWNLOAD = os.path.join(BASE_DIR, "drive_dataset.zip")
TEMP_EXTRACT = os.path.join(BASE_DIR, "drive_extracted")

os.makedirs(TARGET_REAL, exist_ok=True)
os.makedirs(TARGET_AI, exist_ok=True)

def extract_id_from_url(url):
    """Extracts File ID or Folder ID from Google Drive URL."""
    match_folder = re.search(r'folders/([a-zA-Z0-9_-]+)', url)
    if match_folder:
        return match_folder.group(1), True
    match_file = re.search(r'd/([a-zA-Z0-9_-]+)', url) or re.search(r'id=([a-zA-Z0-9_-]+)', url)
    if match_file:
        return match_file.group(1), False
    return url, False

def connect_and_download_drive(drive_url):
    print("==================================================")
    print("      DEEPFORENSIC GOOGLE DRIVE CONNECTION       ")
    print("==================================================")
    print(f"[*] Connecting to Google Drive: {drive_url}")

    resource_id, is_folder = extract_id_from_url(drive_url)

    try:
        if is_folder or "folder" in drive_url:
            folder_url = f"https://drive.google.com/drive/folders/{resource_id}"
            gdown.download_folder(folder_url, output=TEMP_EXTRACT, quiet=False)
        else:
            file_url = f"https://drive.google.com/uc?id={resource_id}"
            gdown.download(file_url, TEMP_DOWNLOAD, quiet=False, fuzzy=True)
            if zipfile.is_zipfile(TEMP_DOWNLOAD):
                print("[*] Extracting ZIP archive...")
                with zipfile.ZipFile(TEMP_DOWNLOAD, 'r') as zip_ref:
                    zip_ref.extractall(TEMP_EXTRACT)
    except Exception as e:
        print(f"[!] Google Drive Connection Error: {e}")
        print("\n🔒 PLEASE UPDATE GOOGLE DRIVE PERMISSIONS:")
        print("1. Open your Google Drive link in browser:")
        print(f"   👉 {drive_url}")
        print("2. Click the 'Share' button in the top right corner.")
        print("3. Change General Access from 👉 'Restricted' to 👉 'Anyone with the link'.")
        print("4. Click 'Copy Link' and run the script again!")
        return

    # Process and organize images into dataset/train/real and dataset/train/ai
    search_dir = TEMP_EXTRACT if os.path.exists(TEMP_EXTRACT) else BASE_DIR
    count_real = 0
    count_ai = 0

    for root, dirs, files in os.walk(search_dir):
        root_lower = root.lower()
        is_ai_folder = any(k in root_lower for k in ["fake", "ai", "synthetic", "generated"])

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

    print(f"[✔] Imported {count_real} Real images and {count_ai} AI images from Google Drive!")

    # Cleanup temporary downloads
    if os.path.exists(TEMP_DOWNLOAD):
        os.remove(TEMP_DOWNLOAD)
    if os.path.exists(TEMP_EXTRACT):
        shutil.rmtree(TEMP_EXTRACT, ignore_errors=True)

    print("[*] Launching PyTorch Training Pipeline on Google Drive Dataset...")
    os.system(f'"{sys.executable}" train.py --epochs 10 --batch_size 16')
    print("==================================================")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Connect Google Drive Dataset")
    parser.add_argument("--url", type=str, required=True, help="Google Drive Shareable Link or Folder URL")
    args = parser.parse_args()
    connect_and_download_drive(args.url)
