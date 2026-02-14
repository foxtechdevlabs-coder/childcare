from pydantic import BaseModel 
from datetime import datetime
from app.schemas.student_schemas import ParentInfo

class Address(BaseModel):
    address_line: str
    city: str
    state: str
    zip_code: str

class CreateUser(BaseModel):
    name: str
    mobile: str
    role: int
    email: str
    password: str

class UserHistoryDetails(BaseModel):
    user_id: int
    firstname: str
    lastname: str
    mobile: str
    role: str
    organisation: str
    address: Address
    email: str
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

class UserProfile(BaseModel):
    id: str
    name: str
    date_of_birth: str
    age: int
    mobile: str
    email: str
    center_name: str
    address_line: str
    city: str
    state: str
    zip_code: str
    created_at: datetime
    updated_at: datetime
    created_by: str
    updated_by: str

class StudentProfile(BaseModel):
    id: str
    name: str
    father_name: str
    mother_name: str
    date_of_birth: str
    age: int
    center_name: str
    parent: ParentInfo