from fastapi import APIRouter, Depends, Query, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from datetime import date
from app.core.db import get_db
from app.crud.dashboard_crud import get_total_center_heads,get_total_centers, get_total_students, get_total_clients, feedback_status_count
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.dashboard_schemas import DashboardOverall, CalendarEvent, NotificationResponse, NotificationRequest
from app.schemas.dashboard_schemas import ClientDashboard, CenterHeadDashboard, ParentingFactResponse
from app.services.attendance_list import get_attendance_list
from app.services.get_calendar_events import get_calendar_events
from app.services.client_dashboard import client_dashboard_details
from app.services.centerhead_dashboard import centerhead_dashboard_details
from app.services.get_notification import get_notification_details
from app.services.get_parenting_facts import get_parenting_facts
from app.services.update_notification import update_notification_details
from app.services.parent_dashboard import parent_dashboard_details
from app.services.get_student_attendance import get_student_attendance
from app.utils.auth_utils import JWTBearer

dashboard_router = APIRouter()

@dashboard_router.get("/attendance")
async def get_dashboard_attendance(role: int, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_attendance_list(role,data,session)
    
@dashboard_router.get("/calendar", response_model=List[CalendarEvent])
async def get_events_dates(month: str,student_id: str | None = None,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return get_calendar_events(month,student_id,data,session)

@dashboard_router.get("/overall", response_model=DashboardOverall)
async def get_dashboard_overview(data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    overview_stats = {
        "clients": get_total_clients(session),
        "center": get_total_centers(session),
        "students": get_total_students(session),
        "center_heads": get_total_center_heads(session)
    }
    return overview_stats

@dashboard_router.get("/feedback")
async def get_feedback_count(month: str, data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return feedback_status_count(month,data,session)

@dashboard_router.get("/client", response_model=List[ClientDashboard])
async def client_dashboard(data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return client_dashboard_details(data, session)

# Mobile API Endpoints
@dashboard_router.get("/centerhead", response_model=CenterHeadDashboard)
async def centerhead_dashboard(data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    get_student_attendance(date.today(), None, data, session)
    dashboard_details = centerhead_dashboard_details(data, session)
    return dashboard_details

# Mobile API Endpoints
@dashboard_router.get("/notification", response_model=List[NotificationResponse])
async def get_notification(offset: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=10),data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_notification_details(offset,limit,data,session)

# Mobile API Endpoints
@dashboard_router.put("/update_notification", response_model=AuthResponseDetails)
async def update_notification(request: List[NotificationRequest], data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_notification_details(request,data,session)

# Mobile API Endpoints
@dashboard_router.get("/parenting_facts", response_model=ParentingFactResponse)
async def parenting_facts(data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_parenting_facts(data,session)

# Mobile API Endpoints
@dashboard_router.get("/parent")
async def parent_dashboard(student_id: str, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return await parent_dashboard_details(student_id,data,session)