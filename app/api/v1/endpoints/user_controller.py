from fastapi import APIRouter, Depends
from typing import Union
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.user_schemas import UserProfile, CreateUser, StudentProfile
from app.services.get_user_profile import user_profile
from app.services.create_user import create_new_user
from app.utils.auth_utils import JWTBearer
 
user_router = APIRouter()
 
# Mobile API Endpoints
@user_router.get("/user_profile", response_model=Union[UserProfile,StudentProfile])
async def get_user_profile(student_id: str|None = None, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return user_profile(student_id,data,session)
  
@user_router.post("/create_user", response_model=AuthResponseDetails)
async def create_user(request:CreateUser,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return create_new_user(request,data,session)