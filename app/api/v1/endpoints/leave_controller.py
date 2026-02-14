import base64
from datetime import date
from typing import List, Optional
from fastapi import APIRouter, Depends, File, UploadFile, Form
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.leave_schemas import ApplyLeaveRequest, LeaveResponse, LeaveDetails
from app.schemas.leave_schemas import LeaveType, ReviewLeaveResponse, ReviewLeaveRequest, LeaveBalance
from app.services.request_leave import create_leave_application
from app.services.get_all_leave_requests import get_all_leave_requests
from app.services.review_request import review_leave_request
from app.services.get_leave_details import get_leave_details
from app.services.leave_balance import get_leave_balance
from app.utils.auth_utils import JWTBearer

leave_router = APIRouter()

# Mobile API Endpoints
@leave_router.post("/apply_leave", response_model=LeaveResponse)
async def request_leave(
    leave_type: LeaveType = Form(...),
    start_date: date = Form(...),
    end_date: date = Form(...),
    reason: str = Form(...),
    document: Optional[UploadFile] = File(None),
    data: object = Depends(JWTBearer()),
    session: Session = Depends(get_db)
):
    request = ApplyLeaveRequest(
        leave_type=leave_type,
        start_date=start_date,
        end_date=end_date,
        reason=reason
    )
    
    if document:
        file_content = await document.read()
        base64_encoded = base64.b64encode(file_content).decode("utf-8")
        request.document = base64_encoded
    
    return create_leave_application(request, data, session)

# Mobile API Endpoints
@leave_router.get("/fetch_all_leave_records", response_model=List[LeaveDetails])
async def fetch_all_leave_records(
    data: object = Depends(JWTBearer()), 
    session: Session = Depends(get_db)
):
    return get_all_leave_requests(data, session)

# Mobile API Endpoints
@leave_router.get("/get_leave_details", response_model=LeaveDetails)
async def fetch_leave_record(
    leave_id: int,
    data: object = Depends(JWTBearer()), 
    session: Session = Depends(get_db)
):
    return get_leave_details(leave_id, data, session)

# Mobile API Endpoints
@leave_router.put("/review_leave_requests",response_model=ReviewLeaveResponse)
async def leave_requests(
    review: ReviewLeaveRequest,
    data: object = Depends(JWTBearer()),
    session: Session = Depends(get_db)
):
    return review_leave_request(review,data,session)

# Mobile API Endpoints
@leave_router.get("/leave_balance", response_model=LeaveBalance)
async def leave_balance(
    data: object = Depends(JWTBearer()),
    session: Session = Depends(get_db)
):
    return get_leave_balance(data,session)
