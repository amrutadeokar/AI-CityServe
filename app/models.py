from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# ---------------- USER MODELS ---------------- #
class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[str] = "user"
    department: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ---------------- SERVICE REQUEST ---------------- #
class ServiceRequest(BaseModel):
    title: str
    description: str
    status: str = "pending"
    created_at: datetime = None


# ---------------- COMPLAINT MODEL ---------------- #
class Complaint(BaseModel):
    department: str
    description: str
    location: str
    image: Optional[str] = None
    status: str = "Pending"
    user_email: Optional[EmailStr] = None
    feedback_given: Optional[bool] = False   # NEW FIELD
     # 🔥 MULTILINGUAL SUPPORT
    language: Optional[str] = "en"
    original_description: Optional[str] = None
    translated_description: Optional[str] = None


# ---------------- FEEDBACK MODEL ---------------- #
class Feedback(BaseModel):
    complaint_id: Optional[str] = None
    service_quality: int
    response_time: int
    ease_of_use: int
    overall_experience: int
    satisfaction: str
    comments: Optional[str] = ""
    anonymous: bool = False
    sentiment: Optional[str] = None
