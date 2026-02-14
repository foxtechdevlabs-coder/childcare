from pydantic import BaseModel
from typing import Optional, List

class ParentDetails(BaseModel):
    parent_name: str
    age: int
    mobile: str
    email: str
    company_email: str
    aadhar_card: Optional[str] = None
    client_id: str

class StudentDetails(BaseModel):
    id: Optional[str] = None
    name: str
    mother_name: str
    father_name: str
    date_of_birth: str
    age: int
    gender: str
    aadhar_card: Optional[str] = None
    birth_certificate: str
    vaccine_certificate: str
    center_id: str
    address_line: str
    city: str
    state: str
    zip_code: str

class CreateStudent(BaseModel):
    parent: ParentDetails
    students: List[StudentDetails]
    
class UpdateParentDetails(BaseModel):
    parent_name: str
    age: int
    mobile: str
    email: str
    company_email: str
    client_id: str

class UpdateStudent(BaseModel):
    parent: UpdateParentDetails
    name: str
    mother_name: str
    father_name: str
    date_of_birth: str
    age: int
    gender: str
    center_id: str
    address_line: str
    city: str
    state: str
    zip_code: str

class CenterDetails(BaseModel):
    id: str
    name: str
    center_type: str
    mobile: str | None = None
    email: str
    address_line: str
    city: str
    state: str
    zip_code: str

class ClientDetails(BaseModel):
    id: str
    name: str
    logo: str

class ParentInfo(BaseModel):
    id: str
    name: str
    mobile: str
    email: str
    company_email: str
    aadhar_card: Optional[str] = None
    client: ClientDetails

class StudentRecord(BaseModel):
    id: str
    parent: ParentInfo
    name: str
    mother_name: str
    father_name: str
    date_of_birth: str
    age: int
    gender: str
    aadhar_card: Optional[str] = None
    birth_certificate: str
    vaccine_certificate: str
    center: CenterDetails
    address_line: str
    city: str
    state: str
    zip_code: str

    class Config:
        from_attributes = True

class StudentResponse(BaseModel):
    id: str
    name: str

class ParentDetails(BaseModel):
    id: str
    name: str
    mobile: str
    email: str

class StudentHistory(BaseModel):
    id: str
    parent: ParentDetails
    name: str
    date_of_birth: str
    city: str
    state: str
    zip_code: str
    center_name: str
    
    class Config:
        from_attributes = True

class StudentListResponse(BaseModel):
    total: int
    data: List[StudentHistory]