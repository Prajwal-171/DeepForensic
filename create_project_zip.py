import os
import zipfile

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
ZIP_NAME = os.path.join(PROJECT_ROOT, "DeepForensic_Project.zip")

EXCLUDE_DIRS = {".venv", "__pycache__", ".git", ".idea", "uploads", "results", "reports"}
EXCLUDE_EXTS = {".pyc", ".pyo", ".log"}

def zip_project():
    print(f"[*] Packaging project into {ZIP_NAME}...")

    with zipfile.ZipFile(ZIP_NAME, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(PROJECT_ROOT):
            # Exclude folders
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]

            for file in files:
                if file == "DeepForensic_Project.zip":
                    continue
                ext = os.path.splitext(file)[1]
                if ext in EXCLUDE_EXTS:
                    continue

                abs_file = os.path.join(root, file)
                rel_file = os.path.relpath(abs_file, PROJECT_ROOT)

                zipf.write(abs_file, os.path.join("DeepForensic_Project", rel_file))

    print(f"[✔] Project ZIP archive created successfully!")
    print(f"[✔] File Path: {ZIP_NAME}")
    print(f"[✔] Zip File Size: {os.path.getsize(ZIP_NAME) / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    zip_project()
