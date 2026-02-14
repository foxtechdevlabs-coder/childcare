from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.centerhead_schemas import CreateCenterHead, UpdateCenterHead, CenterHeadRecord, CenterHeadDetails
from app.services.get_centerhead import get_centerhead_record
from app.services.centerhead_list import get_centerhead_by_id
from app.services.create_centerhead import create_new_centerhead
from app.services.update_centerhead import update_centerhead_record
from app.services.delete_centerhead import delete_centerhead_record
from app.services.centerhead_activity import update_centerhead_activity
from app.utils.auth_utils import JWTBearer
 
centerhead_router = APIRouter()

@centerhead_router.get("/get_centerhead", response_model=List[CenterHeadRecord])
async def get_centerhead(data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_centerhead_record(data,session)

@centerhead_router.get("/get_centerhead/{center_id}", response_model=CenterHeadDetails)
async def centerhead_list(center_id: str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_centerhead_by_id(center_id, data, session)

@centerhead_router.post("/create_centerhead", response_model=AuthResponseDetails)
async def create_centerhead(request:CreateCenterHead, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return create_new_centerhead(request,data,session)

@centerhead_router.put("/update_centerhead", response_model=AuthResponseDetails)
async def update_centerhead(centerhead_id:str, request: UpdateCenterHead, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_centerhead_record(centerhead_id,request,data,session)

@centerhead_router.delete("/delete_centerhead", response_model=AuthResponseDetails)
async def delete_centerhead(centerhead_id:str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return delete_centerhead_record(centerhead_id,data,session)

@centerhead_router.put("/centerhead_activity", response_model=AuthResponseDetails)
async def centerhead_activity(centerhead_id: str, is_active: bool, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_centerhead_activity(centerhead_id, is_active, data, session)