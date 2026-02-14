from pydantic import BaseModel, field_serializer
from zoneinfo import ZoneInfo
from typing import Optional, List
from datetime import datetime, timezone

class FeedbackListResponse(BaseModel):
    id: int
    parent_id: str
    parent_name: str
    student_name: str
    feedback_content: str
    filename: Optional[str]
    attachment: Optional[str]
    resolved: Optional[bool]
    created_at: datetime

    class Config:
        from_attributes = True

    @field_serializer("created_at")
    def convert_to_ist(self, v: datetime) -> str:
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        return v.astimezone(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y, %I:%M %p")