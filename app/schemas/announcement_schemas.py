from pydantic import BaseModel, field_validator
from zoneinfo import ZoneInfo
from datetime import datetime, timezone 
from typing import List, Optional

class NewAnnouncement(BaseModel):
    id: int
    title: str
    description: str
    audience: List[int]
    has_attachment: bool
    
    class Config:
        from_attributes = True

class AnnouncementResponse(BaseModel):
    success: bool
    message: str
    announcement: NewAnnouncement

class AnnouncementRequest(BaseModel):
    title: str
    description:str
    filename: Optional[str] = None
    attachment: Optional[str] =None
    audience: str

class AnnouncementHistory(BaseModel):
    id: int
    title: str
    description: str
    has_attachment: Optional[bool] = None
    filename: Optional[str] = None
    attachment: Optional[str] = None
    audience: list
    created_at: datetime

    @field_validator("created_at", mode="after")
    @classmethod
    def convert_to_ist(cls, v: datetime) -> datetime:
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        return v.astimezone(ZoneInfo("Asia/Kolkata"))

    class Config:
        json_encoders = {
            datetime: lambda v: v.strftime("%d-%m-%Y, %I:%M %p")
        }

class UpdateAnnouncement(BaseModel):
    id: int
    title: str
    description: str
    audience: str