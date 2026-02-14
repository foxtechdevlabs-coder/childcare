from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.attendance_schemas import CenterHeadAttendance, StudentAttendance, AttendanceResponse, AttendanceRecord
from app.services.centerhead_attendance import centerhead_attendance
from app.services.get_centerhead_attendance import get_centerhead_attendance
from app.services.student_attendance import student_attendance
from app.services.get_student_attendance import get_student_attendance
from app.services.student_attendance_info import student_attendance_info
from app.services.centerhead_monthly_attendance import get_centerhead_monthly_attendance
from app.services.student_monthly_attendance import get_student_monthly_attendance
from app.services.download_attendance_record import download_attendance_record
from app.utils.auth_utils import JWTBearer

attendance_router = APIRouter()

# Mobile API Endpoints
@attendance_router.post("/centerhead_daily_attendance", response_model=AuthResponseDetails)
async def centerhead_daily_attendance(status: bool, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return centerhead_attendance(status,data,session)

# Mobile API Endpoints
@attendance_router.get("/get_centerhead_attendance", response_model=CenterHeadAttendance)
async def get_centerhead_daily_attendance(date: date, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_centerhead_attendance(date,data,session)

# Mobile API Endpoints
@attendance_router.post("/student_daily_attendance", response_model=AuthResponseDetails)
async def student_daily_attendance(student_id: str, status: bool, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return student_attendance(student_id,status,data,session)

# Mobile API Endpoints
@attendance_router.get("/get_student_attendance", response_model=List[StudentAttendance])
async def get_student_daily_attendance(date: date, center_id: Optional[str] = None, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_student_attendance(date,center_id,data,session)

# Mobile API Endpoints
@attendance_router.get("/student_attendance_info", response_model=AttendanceResponse)
async def get_attendance_info(student_id: str, date: date, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return student_attendance_info(student_id,date,data,session)

@attendance_router.post("/attendance_record")
async def attendance_record(request: AttendanceRecord,data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return download_attendance_record(request,data,session)

@attendance_router.get("/centerhead_monthly_attendance", response_model=List[CenterHeadAttendance])
async def centerhead_monthly_attendance(month: str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_centerhead_monthly_attendance(month,data,session)

@attendance_router.get("/student_monthly_attendance", response_model=List[AttendanceResponse])
async def student_monthly_attendance(month: str, student_id: str|None = None, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_student_monthly_attendance(month,student_id,data,session)