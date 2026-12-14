import uvicorn

if __name__ == "__main__":
    print("[*] Starting DeepForensic AI Server on http://127.0.0.1:8000 ...")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
