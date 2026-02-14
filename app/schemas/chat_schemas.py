from pydantic import BaseModel
from typing import Optional,List
from datetime import datetime

class Chat(BaseModel):
    sender_id: str
    receiver_id: str
    messages: str

class ChatResponse(BaseModel):
    message: str
    data: dict

class Message(BaseModel):
    message_id: int
    role: str
    session_id: str
    sender_id: str
    receiver_id: str
    messages: str
    seen: bool
    created_at: datetime

class ChatListResponse(BaseModel):
    id: str
    name: str
    parent_id: str
    messages: List[Message]
    