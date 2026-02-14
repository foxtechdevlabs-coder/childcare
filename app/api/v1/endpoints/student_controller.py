from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.student_schemas import CreateStudent, StudentListResponse, StudentRecord, StudentResponse, StudentHistory
from app.services.create_student import create_student_record
from app.services.student_list import get_student_record
from app.services.fetch_students import fetch_student_list
from app.services.student_profile import get_student_profile
from app.services.update_student import update_student_record
from app.services.delete_student import delete_student_record
from app.utils.auth_utils import JWTBearer

student_router = APIRouter()

@student_router.get("/get_student", response_model=StudentListResponse)
async def get_student(offset: int | None = None, 
                      limit: int | None = None, 
                      student_name: str | None = None,
                      parent_name: str | None = None,
                      center_name: str | None = None,
                      parent_mobile: str | None = None,
                      parent_email: str | None = None,
                      date_of_birth: str | None = None,
                      city: str | None = None,
                      state: str | None = None,
                      data: object = Depends(JWTBearer()), 
                      session: Session = Depends(get_db)):
    return get_student_record(offset,limit,student_name,parent_name,center_name,parent_mobile,parent_email,date_of_birth,city,state,data,session)

@student_router.get("/get_student_profile/{student_id}", response_model=StudentRecord)
async def student_profile(student_id: str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_student_profile(student_id,data,session)
    
@student_router.post("/create_student", response_model=AuthResponseDetails)
async def create_student(request: CreateStudent, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return create_student_record(request,data,session)

@student_router.put("/update_student", response_model=AuthResponseDetails)
async def update_student(parent_id:str, request: CreateStudent, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_student_record(parent_id,request,data,session)

@student_router.delete("/delete_student", response_model=AuthResponseDetails)
async def delete_student(student_id:str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return delete_student_record(student_id,data,session)

@student_router.get("/fetch_students", response_model=List[StudentResponse])
async def fetch_students(data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return fetch_student_list(data,session)