from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class EvidenceOut(BaseModel):
    id: int
    evidence_number: str
    case_id: int
    filename: str
    original_filename: str
    file_type: str
    file_size: int
    sha256_hash: str
    uploaded_by_id: int
    uploaded_at: datetime
    status: str

    class Config:
        from_attributes = True

class IntegrityVerifyOut(BaseModel):
    evidence_id: int
    original_hash: str
    current_hash: str
    status: str  # Integrity Verified, Integrity Mismatch, Evidence Missing
    verified_at: datetime
