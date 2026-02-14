from fastapi.routing import APIRouter
from fastapi import Depends
from typing import List, Union, Optional
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.milestone_schemas import MileStoneRequest
from app.services.student_milestone import update_student_milestone
from app.services.list_student_milestones import get_student_milestones
from app.utils.auth_utils import JWTBearer

milestones_router = APIRouter()

# Mobile API Endpoints
@milestones_router.get("/list_student_milestones")
async def list_student_milestones(student_id: str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_student_milestones(student_id,data,session)

# Mobile API Endpoints
@milestones_router.put("/student_milestone", response_model=AuthResponseDetails)
async def student_milestone(request: MileStoneRequest, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_student_milestone(request,data,session)