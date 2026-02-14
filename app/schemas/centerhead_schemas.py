from pydantic import BaseModel 
from typing import List
from app.schemas.student_schemas import ParentInfo

class Address(BaseModel):
    address_line: str
    city: str
    state: str
    zip_code: str

class CreateCenterHead(BaseModel):
    center_id: str  
    name: str
    mobile: str
    email: str
    date_of_birth: str
    age: int
    gender: str
    address: Address

class UpdateCenterHead(BaseModel):
    center_id: str  
    name: str
    mobile: str
    date_of_birth: str
    age: int
    gender: str
    email: str
    address: Address

class CenterHeadRecord(BaseModel):
    id: str
    center_id: str
    center_name: str
    center_type: str
    name: str
    mobile: str
    email: str
    date_of_birth: str
    age: int
    gender: str
    address_line: str
    is_active: bool
    city: str
    state: str
    zip_code: str
    
    class Config:
        from_attributes = True

class StudentRecord(BaseModel):
    id: str
    name: str
    mother_name: str
    father_name: str
    date_of_birth: str
    age: int
    gender: str
    parent: ParentInfo
    address_line: str
    city: str
    state: str
    zip_code: str

class CenterHeadDetails(BaseModel):
    id: str
    center_id: str
    center_name: str
    name: str
    mobile: str
    email: str
    date_of_birth: str
    age: int
    gender: str
    address_line: str
    city: str
    state: str
    zip_code: str
    is_active: bool
    student: List[StudentRecord]
    
    