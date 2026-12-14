from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class CaseCreate(BaseModel):
    title: str
    description: Optional[str] = None
    case_type: str = "Digital Forensic"
    priority: str = "Medium"

class CaseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    case_type: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None

class CaseOut(BaseModel):
    id: int
    case_number: str
    title: str
    description: Optional[str]
    case_type: str
    priority: str
    status: str
    created_by_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CaseMemberAssign(BaseModel):
    user_ids: List[int]
