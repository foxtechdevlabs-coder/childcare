from fastapi.routing import APIRouter
from fastapi import Depends, Body
from datetime import date
from typing import List, Optional
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.event_schemas import CreateActivity, GetActivity, StudentActivity, GetDhinasariActivity, UpdateDhinasariActivity
from sqlalchemy.orm import Session
from app.services.create_activity import create_new_activity
from app.services.get_activity import get_activity_info
from app.services.get_students_activity import get_students_activity_info
from app.services.fetch_dhinasari_activities import get_dhinasari_activities
from app.services.update_dhinasari_activities import update_dhinasari
from app.utils.auth_utils import JWTBearer

activity_router = APIRouter()

# Mobile API Endpoints
@activity_router.post("/create_activity", response_model=AuthResponseDetails)
async def create_activity(request: CreateActivity, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return create_new_activity(request,data,session)

# Mobile API Endpoints
@activity_router.get("/get_students_activities", response_model=List[StudentActivity])
async def get_students_activity(date: date, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_students_activity_info(date,data,session)

# Mobile API Endpoints
@activity_router.get("/get_activity", response_model=Optional[GetActivity|AuthResponseDetails])
async def get_activity(student_id: str | None = None, activity_id: int | None = None, date: date | None = None, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_activity_info(student_id,activity_id,date,data,session)

# Mobile API Endpoints
@activity_router.get("/get_dhinasari_activities", response_model=GetDhinasariActivity)
async def fetch_dhinasari_activities(data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_dhinasari_activities(data, session)

# Mobile API Endpoints
@activity_router.put("/get_dhinasari_activities_today", response_model=AuthResponseDetails)
async def update_dhinasari_activities(request: UpdateDhinasariActivity, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_dhinasari(request,data,session)