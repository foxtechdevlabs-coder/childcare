from sqlalchemy import Column, Integer, String, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.ext.mutable import MutableList
from datetime import datetime
from app.core.db import Base

class Chat(Base):
    __tablename__ = "chats"

    id  = Column(Integer, primary_key=True, index=True, autoincrement=True)
    role = Column(String, nullable=True)
    session_id = Column(String, nullable=True)
    sender_id = Column(String, nullable=True)
    receiver_id = Column(String, nullable=True)
    messages = Column(String, nullable=True)
    seen = Column(Boolean, default=False)
    created_at = Column(String, default=datetime.utcnow)
    updated_at = Column(String, default=datetime.utcnow, onupdate=datetime.utcnow)
    