import os
import urllib.request

DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset")
TRAIN_REAL = os.path.join(DATASET_DIR, "train", "real")
TRAIN_AI = os.path.join(DATASET_DIR, "train", "ai")
VAL_REAL = os.path.join(DATASET_DIR, "val", "real")
VAL_AI = os.path.join(DATASET_DIR, "val", "ai")

for d in [TRAIN_REAL, TRAIN_AI, VAL_REAL, VAL_AI]:
    os.makedirs(d, exist_ok=True)

print("[*] Setting up dataset folders:")
print(f"  • Real Images Folder : {TRAIN_REAL}")
print(f"  • AI Images Folder   : {TRAIN_AI}")
print(f"  • Validation Real    : {VAL_REAL}")
print(f"  • Validation AI      : {VAL_AI}")
