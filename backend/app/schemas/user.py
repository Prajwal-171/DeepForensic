from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserRegister(BaseModel):
    full_name: str
    username: str
    email: EmailStr
    password: str
    requested_role: str = "Forensic Analyst"
    purpose: str

class UserLogin(BaseModel):
    username_or_email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    full_name: str
    username: str
    email: str
    requested_role: str
    role: str
    purpose: Optional[str] = None
    is_active: bool
    is_approved: bool
    created_at: datetime

    class Config:
        from_attributes = True

class UserRoleUpdate(BaseModel):
    role: str
    is_active: bool
    is_approved: bool
