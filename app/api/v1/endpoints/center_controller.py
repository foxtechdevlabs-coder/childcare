from fastapi.routing import APIRouter
from fastapi import Depends
from typing import List
from app.utils.auth_utils import JWTBearer
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.center_schemas import CreateCenter,CenterHistoryDetails
from app.services.create_center import create_new_center
from app.services.list_center import list_center_history
from app.services.get_center_details import list_center_details
from app.services.get_center import get_center_records
from app.services.center_student_info import get_center_student_records
from app.services.update_center import update_new_center
from app.services.delete_center import delete_existing_center
from app.services.center_activity import update_center_activity
from app.services.center_list import center_list_service
from sqlalchemy.orm import Session

center_router = APIRouter()

@center_router.post("/create_center", response_model=AuthResponseDetails)
async def create_center(request:CreateCenter,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return create_new_center(request,data,session)

@center_router.get("/center_list")
async def center_list(center_head: bool, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return center_list_service(center_head,data,session)

@center_router.get("/center_history", response_model=list[CenterHistoryDetails])
async def list_center(data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return list_center_history(data,session)

@center_router.get("/center_history/{center_id}", response_model=CenterHistoryDetails)
async def get_center_details(center_id: str,data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return list_center_details(center_id,data,session)

@center_router.get("/get_center/{client_id}", response_model=List[CenterHistoryDetails])
async def get_center(client_id: str,data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_center_records(client_id,data,session)

@center_router.get("/center_student_info/{client_id}")
async def center_student_info(client_id: str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_center_student_records(client_id,data,session)

@center_router.put("/update_center/{center_id}", response_model=AuthResponseDetails)
async def update_center(center_id: str, request:CreateCenter,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return update_new_center(center_id,request,data,session)

@center_router.delete("/delete_center/{center_id}", response_model=AuthResponseDetails)
async def delete_center(center_id: str,data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return delete_existing_center(center_id,data,session)

@center_router.put("/center_activity", response_model=AuthResponseDetails)
async def center_activity(center_id: str, is_active: bool, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_center_activity(center_id, is_active, data, session)