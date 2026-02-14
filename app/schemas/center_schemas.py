from pydantic import BaseModel, EmailStr
from datetime import datetime

class CreateCenter(BaseModel):
    client_id: str
    name: str
    center_type: str
    mobile: str | None = None
    email: EmailStr
    no_of_slots: int
    available_slots_per_month: int | None = None
    address_line: str
    city: str
    state: str
    zip_code: str

class CenterHistoryDetails(BaseModel):
    id: str
    client_id: str
    client_name: str
    name: str
    center_type: str
    mobile: str | None = None
    email: str
    no_of_slots: int
    available_slots_per_month: int | None = None
    address_line: str
    is_active: bool
    city: str
    state: str
    zip_code: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True