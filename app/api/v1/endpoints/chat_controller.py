from fastapi import APIRouter, Depends, Form, UploadFile, File
from typing import Optional
from sqlalchemy.orm import Session
from typing import List
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.chat_schemas import Chat, ChatResponse, ChatListResponse
from app.schemas.feedback_schemas import FeedbackListResponse
from app.services.create_chat import chat_services
from app.services.list_chat import list_chat_messages
from app.services.new_feedback import new_feedback_submission
from app.services.list_feedback import list_all_feedback
from app.services.resolve_feedback import resolve_feedback_service
from app.utils.auth_utils import JWTBearer

chat_router = APIRouter()

@chat_router.get("/list_chat")
async def list_chat(student_id: str|None = None, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return list_chat_messages(student_id,data,session)

@chat_router.post("/create_chat", response_model=ChatResponse)
async def create_chat(request:Chat,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return chat_services(request,data,session)

@chat_router.post("/submit_feedback", response_model=AuthResponseDetails)
async def new_feedback(feedback: str = Form(...),
                       file: Optional[UploadFile] = File(None),
                       data:object=Depends(JWTBearer()),
                       session: Session = Depends(get_db)):
    return new_feedback_submission(feedback,file,data,session)

@chat_router.get("/list_feedback", response_model=List[FeedbackListResponse])
async def list_feedback(offset: int | None = None, limit: int | None = None, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return list_all_feedback(offset,limit,data,session)

@chat_router.patch("/feedback/{id}/resolve", response_model=AuthResponseDetails)
async def resolve_feedback(id: int, resolved: bool, data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return resolve_feedback_service(id,resolved,data,session)

# @router.put("/update_chat", response_model=AuthResponseDetails)
# async def update_chat(request:ProviderAnswer,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
#     return update_solution(request,data,session)