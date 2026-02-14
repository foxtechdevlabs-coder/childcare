from pydantic import BaseModel
from datetime import date, time, datetime
from typing import List,Optional
from app.schemas.dashboard_schemas import EventType

class CreateEvent(BaseModel):
    type: EventType
    title: str
    start_date: date
    start_time: time
    end_date: date
    end_time: time
    description: str
    client_id: str
    center_id: str
    student_id: List[str] 

class Meals(BaseModel):
    breakfast: Optional[str]
    fruit: Optional[bool]
    lunch: Optional[str]
    milk: Optional[str]
    early_dinner: Optional[str]

class Reminders(BaseModel):
    diapers_covers: Optional[bool]
    bed_sheet: Optional[bool]
    cloths: Optional[bool]
    cream_lotion_powder_hair_oil_comb: Optional[bool]
    milk_powder_cerelac: Optional[bool]
    none: Optional[bool]

class CreateActivity(BaseModel):
    student_id: str
    body_temperature: Optional[str]
    date: date
    yesterday_condition: str
    good_sleep: bool
    had_breakfast: bool
    meals: Meals
    nap: Optional[str]
    mood: Optional[str]
    reminders: Reminders
    time_in: Optional[str]
    time_out: Optional[str]
    supervisor_signature: Optional[str]

class GetActivity(BaseModel):
    student_id: str
    body_temperature: Optional[str]
    date: date
    yesterday_condition: str
    good_sleep: bool
    had_breakfast: bool
    meals: Meals
    nap: Optional[str]
    mood: Optional[str]
    reminders: Reminders
    time_in: Optional[str]
    time_out: Optional[str]
    supervisor_signature: Optional[str]

    class Config:
        from_attributes = True

class StudentActivity(BaseModel):
    student_id: str
    name: str
    activity_id: Optional[int] = None
    activity: bool
    date: date
    updated_at: Optional[datetime] = None

class GetDhinasariActivity(BaseModel):
    centerhead_id: str
    date: date
    activity: list

    class Config:
        from_attributes = True

class UpdateDhinasariActivity(BaseModel):
    activities: list