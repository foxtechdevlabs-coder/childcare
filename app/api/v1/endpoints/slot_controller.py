from datetime import date
from typing import List, Union
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.slot_schemas import SlotDetails, BookSlots, SlotHistory, SlotsInfo, PaymentRequest
from app.services.get_slots_availablity import list_slots_availablity
from app.services.book_slots import slots_booking_service, slot_reservation
from app.services.slots_history import get_slots_history
from app.services.slots_info import slots_data
from app.services.client_slots import client_slots_service
from app.services.verify_payment import verify_payment_service
from app.utils.auth_utils import JWTBearer
 
slot_router = APIRouter()

# Mobile API Endpoints
@slot_router.get("/slots_availablity", response_model=SlotDetails)
async def get_slots_availablity(date: date, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return list_slots_availablity(date,data,session)

# Mobile API Endpoints
@slot_router.post("/book_slots", response_model=AuthResponseDetails)
async def book_slots(request: BookSlots, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return slots_booking_service(request,data,session)

@slot_router.get("/get_slots_history", response_model=List[SlotHistory])
async def slots_history(data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_slots_history(data,session)

@slot_router.get("/slots_info/{center_id}", response_model=Union[SlotsInfo, AuthResponseDetails])
async def slots_info(center_id: str, date: date, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return slots_data(center_id,date,data,session)

@slot_router.get("/client_slots")
async def client_slots(date: date, center_id:str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return client_slots_service(date,center_id,data,session)

@slot_router.post("/slot-reservation")
def slot_booking(request: BookSlots, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return slot_reservation(request, data, session)
    
@slot_router.post("/verify-payment")
def verify_payment(payload: PaymentRequest, session: Session = Depends(get_db)):
    return verify_payment_service(payload, session)