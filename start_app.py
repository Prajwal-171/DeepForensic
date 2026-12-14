import subprocess
import sys
import time

print("[*] Launching DeepForensic AI Web Server...")
venv_python = sys.executable

proc = subprocess.Popen([venv_python, "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"])
print(f"[✔] Server started successfully with PID: {proc.pid}")
print("[✔] Access URL: http://127.0.0.1:8000/login")

# Keep process alive
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    proc.terminate()
