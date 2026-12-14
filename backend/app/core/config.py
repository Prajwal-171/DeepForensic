import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "DeepForensic: AI-Assisted Digital Forensic Investigation System"
    VERSION: str = "2.0.0"
    API_V1_STR: str = "/api/v1"

    # Security & JWT
    SECRET_KEY: str = os.getenv("SECRET_KEY", "deepforensic_super_secret_jwt_key_2025_academic_forensics")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours

    # Database
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(BASE_DIR, 'deepforensic.db')}")

    # Directories
    UPLOADS_DIR: str = os.path.join(BASE_DIR, "uploads")
    RESULTS_DIR: str = os.path.join(BASE_DIR, "results")
    REPORTS_DIR: str = os.path.join(BASE_DIR, "reports")
    RAG_STORAGE_DIR: str = os.path.join(BASE_DIR, "rag_storage")

    class Config:
        case_sensitive = True

settings = Settings()

# Ensure required directories exist
for path in [settings.UPLOADS_DIR, settings.RESULTS_DIR, settings.REPORTS_DIR, settings.RAG_STORAGE_DIR]:
    os.makedirs(path, exist_ok=True)
