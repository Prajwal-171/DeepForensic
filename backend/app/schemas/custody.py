from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CustodyOut(BaseModel):
    id: int
    evidence_id: int
    case_id: int
    user_id: int
    event_type: str
    description: str
    timestamp: datetime
    previous_hash: Optional[str]
    event_hash: str

    class Config:
        from_attributes = True
