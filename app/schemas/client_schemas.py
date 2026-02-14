from pydantic import BaseModel, EmailStr
from datetime import datetime

class ClientDetails(BaseModel):
    name: str
    mobile: str | None = None
    email: EmailStr
    logo: str
    address_line: str
    city: str
    state: str
    zip_code: str

class ClientHistoryDetails(BaseModel):
    id: str
    name: str
    mobile: str | None = None
    email: str
    logo: str
    address_line: str
    city: str
    state: str
    zip_code: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
