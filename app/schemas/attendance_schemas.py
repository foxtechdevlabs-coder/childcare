from pydantic import BaseModel
from datetime import date, time

class CenterHeadAttendance(BaseModel):
    center_head_id: str
    date: date
    check_in_status: bool | None = None   
    check_in_time: time | None = None
    check_out_status: bool | None = None
    check_out_time: time | None = None

    class Config:
        from_attributes = True

class StudentAttendance(BaseModel):
    center_head_id: str
    student_name: str
    parent_name: str
    student_id: str
    date: date
    check_in_status: bool | None = None   
    check_in_time: time | None = None
    check_out_status: bool | None = None
    check_out_time: time | None = None

    class Config:
        from_attributes = True
        json_encoders = {
            date: lambda v: v.strftime('%d-%m-%Y') if isinstance(v, date) else v
        }

class AttendanceResponse(BaseModel):
    center_head_id: str
    student_id: str
    date: date
    check_in_status: bool | None = None  
    check_in_time: time | None = None
    check_out_status: bool | None = None
    check_out_time: time | None = None

    class Config:
        from_attributes = True

class AttendanceRecord(BaseModel):
    id: str
    role: int
    start_date: date
    end_date: date