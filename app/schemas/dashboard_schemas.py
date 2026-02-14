from pydantic import BaseModel, field_serializer
from zoneinfo import ZoneInfo
from typing import List, Optional
from datetime import datetime, time, date, timezone
import enum

class AttendanceStatus(str, enum.Enum):
    present = "present"
    absent = "absent"

class EventType(str, enum.Enum):
    Event = "Event"
    Field_Trip = "Field Trip"
    Fire_Drill = "Fire Drill"
    Lockdown_Drill = "Lockdown Drill"
    Training = "Training"
    Parent_Meeting = "Parent Meeting"
    Enrollment_Day = "Enrollment Day"
    Holiday_Closure = "Holiday Closure"
    Celebration = "Celebration"
    Performance = "Performance"
    
class DashboardOverall(BaseModel):
    clients: int
    center: int
    students: int
    center_heads: int

class DashboardAttendance(BaseModel):
    actual_count: int
    present_count: int

class DashboardTodayRatio(BaseModel):
    students: int
    center_heads: int
    students_on_leave: int
    center_heads_on_leave: int

class CalendarEvent(BaseModel):
    id: int
    title: str
    description: str
    start_date: datetime
    start_time: time
    end_date: datetime
    end_time: time
    type: str
    client_id: str
    client_name: str
    center_id: str
    center_name: str
    student_id: List[str]
    is_event_author: bool

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.strftime('%d-%m-%Y') if isinstance(v, datetime) else v
        }

class DashboardCalendar(BaseModel):
    view: str
    events: List[CalendarEvent]

class ImportantDate(BaseModel):
    event_id: int
    event_type: str
    event_title: str
    event_date: str
    event_time: str
    description: str

class ClientDashboard(BaseModel):
    id: str
    name: str
    center_type: str
    mobile: str
    email: str
    address_line: str
    city: str
    state: str
    zip_code: str
    centerhead_name: str
    student_count: int
    centerhead_count: int
    student_present_count: int
    centerhead_present_count: int

class CenterHeadDashboard(BaseModel):
    student_count: int
    checkin_count: int
    checkout_count: int
    pending_count: int
    latest_completed_activities: list

class NotificationRequest(BaseModel):
    id: int
    is_read: bool

class NotificationResponse(BaseModel):
    id: int
    title: str
    type: str
    date: Optional[date] 
    time: Optional[time]
    message: str
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True

    @field_serializer("created_at")
    def convert_to_ist(self, v: datetime) -> str:
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        return v.astimezone(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y, %I:%M %p")

class ParentingFactResponse(BaseModel):
    id: int
    fact: str

    class Config:
        from_attributes = True