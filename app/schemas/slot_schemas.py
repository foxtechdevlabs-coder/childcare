from pydantic import BaseModel
from typing import Optional, List
from datetime import date,time

class SlotDetails(BaseModel):
    center_id: str
    center_name: str
    total_slots: int
    balance_slots: int
    pending_available_slots: Optional[int] = None

class BookSlots(BaseModel):
    center_id: str
    total_slots: int
    booked_slot_count: int
    booked_date: Optional[str] = None
    slot_session: int

class SlotHistory(BaseModel):
    id: int
    center_name: str
    center_location: str
    parent_name: str
    booked_date: date
    created_date: str
    created_time: str

class SlotsInfo(BaseModel):
    center_id: str
    date: date
    total_slots: Optional[int] = None
    balance_slots: Optional[int] = None
    slots: Optional[list] = None

class PaymentRequest(BaseModel):
    order_id: str
    payment_id: str
    signature: str
    booking_id: int