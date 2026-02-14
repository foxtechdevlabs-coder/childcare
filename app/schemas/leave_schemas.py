from pydantic import BaseModel, field_serializer
from zoneinfo import ZoneInfo
from typing import Optional
from datetime import date, datetime, timezone
import enum

class LeaveType(str, enum.Enum):
    sick_leave = "Sick Leave"
    casual_leave = "Casual Leave"
    earned_leave = "Earned Leave"
    Other = "Other"

class ApprovalStatus(str, enum.Enum):
    Approved = "Approved"
    Rejected = "Rejected"
    Pending = "Pending"

class ApplyLeaveRequest(BaseModel):
    leave_type: LeaveType
    start_date: date
    end_date: date
    reason: str
    document: Optional[str] = None

class LeaveDetails(BaseModel):
    id: int
    centerhead_id: str
    centerhead_name: str
    center_id: str
    center_name: str
    leave_type: LeaveType
    start_date: str
    end_date: str
    reason: str
    document: Optional[str] = None
    status: ApprovalStatus
    reviewed_at: Optional[date] = None
    created_at: datetime

    class Config:
        from_attributes = True

    @field_serializer("created_at")
    def convert_to_ist(self, v: datetime) -> str:
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        return v.astimezone(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y, %I:%M %p")

class LeaveForm(BaseModel):
    id: int
    centerhead_id: str
    leave_type: LeaveType
    start_date: date
    end_date: date
    reason: str
    document: Optional[str] = None
    status: ApprovalStatus
    created_at: datetime

class LeaveResponse(BaseModel):
    success: bool
    leave: LeaveForm

class ReviewLeaveRequest(BaseModel):
    leave_id: int
    status: ApprovalStatus  

class ReviewLeaveResponse(BaseModel):
    success: bool
    message: str

class LeaveBalance(BaseModel):
    centerhead_id: str
    total_casual_leave: int
    balance_casual_leave: int
    total_earned_leave: int
    balance_earned_leave: int
    total_sick_leave: int
    balance_sick_leave: int