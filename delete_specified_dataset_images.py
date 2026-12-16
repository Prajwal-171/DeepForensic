import os, glob

print("==================================================")
print("  DELETING SPECIFIED DATASET IMAGES & BENCHMARKS  ")
print("==================================================")

train_real = "dataset/train/real"
train_ai = "dataset/train/ai"
val_real = "dataset/val/real"
val_ai = "dataset/val/ai"

deleted_files = 0

# 1. Delete real_curly_beard_man_portrait files
for folder in [train_real, val_real]:
    if os.path.exists(folder):
        for f in os.listdir(folder):
            if "curly_beard_man" in f:
                p = os.path.join(folder, f)
                try:
                    os.remove(p)
                    print(f"[-] Deleted portrait file: {f}")
                    deleted_files += 1
                except Exception:
                    pass

# 2. Delete all ai_deepfake_benchmark_* files
for folder in [train_ai, val_ai]:
    if os.path.exists(folder):
        for f in os.listdir(folder):
            if "ai_deepfake_benchmark" in f:
                p = os.path.join(folder, f)
                try:
                    os.remove(p)
                    deleted_files += 1
                except Exception:
                    pass

print(f"[✔] Successfully deleted {deleted_files} specified dataset images!")

print("\n[*] Remaining Dataset File Counts:")
print(f"    • Real Photographs   : {len(os.listdir(train_real))} files")
print(f"    • AI / Deepfakes     : {len(os.listdir(train_ai))} files")
print("==================================================")
