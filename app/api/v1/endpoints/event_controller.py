from fastapi.routing import APIRouter
from fastapi import Depends
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.event_schemas import CreateEvent
from sqlalchemy.orm import Session
from app.services.create_event import create_new_event
from app.services.update_event import update_event_services
from app.services.delete_event import delete_event_services
from app.utils.auth_utils import JWTBearer

event_router = APIRouter()

@event_router.post("/create_event", response_model=AuthResponseDetails)
async def create_event(request: CreateEvent, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return create_new_event(request,data,session)

@event_router.put("/update_event/{event_id}", response_model=AuthResponseDetails)
async def update_event(event_id: str, request: CreateEvent, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_event_services(event_id,request,data,session)

@event_router.delete("/delete_event/{event_id}", response_model=AuthResponseDetails)
async def delete_event(event_id: str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return delete_event_services(event_id,data,session)
