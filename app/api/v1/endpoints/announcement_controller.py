import base64
from fastapi import APIRouter, Depends, Body, Form, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.announcement_schemas import AnnouncementRequest, AnnouncementResponse, AnnouncementHistory, UpdateAnnouncement
from app.services.new_announcement import create_new_announcement
from app.services.get_announcement_list import get_announcement_list
from app.services.update_announcement import update_announcement_service
from app.services.delete_announcement import delete_announcement_service
from app.utils.auth_utils import JWTBearer

announcement_router = APIRouter()

@announcement_router.post("/new_announcement", response_model=AnnouncementResponse)
async def new_announcement(title: str = Form(...),
                           description: str = Form(...),
                           attachment: Optional[UploadFile] = File(None),
                           audience: str = Form(...),
                           data: object = Depends(JWTBearer()),
                           session: Session = Depends(get_db)):
    
    request = AnnouncementRequest(
            title = title,
            description = description,
            audience = audience
        )
    
    attachment_data = None
    if attachment and attachment.filename:
        filename = attachment.filename
        file_content = await attachment.read()
        attachment_data = base64.b64encode(file_content).decode('utf-8')
        request.filename = filename
        request.attachment = attachment_data
        
    return create_new_announcement(request,data,session)

@announcement_router.get("/fetch_all_announcement", response_model=List[AnnouncementHistory])
async def fetch_all_announcement(data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_announcement_list(data,session)

@announcement_router.put("/update_announcement", response_model=AnnouncementResponse)
async def update_announcement(request: UpdateAnnouncement, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_announcement_service(request,data,session)
    
@announcement_router.delete("/delete_announcement/{aid}")
async def delete_announcement(aid:str, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return delete_announcement_service(aid,data,session)