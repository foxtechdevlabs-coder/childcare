from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Centers(Base):
    __tablename__ = "centers"

    id = Column(String, primary_key=True, index=True)
    client_id = Column(String, ForeignKey("clients.id"), nullable=False)
    name = Column(String, nullable=True)
    center_type = Column(String, nullable=False)
    mobile = Column(String, nullable=True)
    email = Column(String, unique=True, nullable=False)
    address_line = Column(String, nullable=False)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    zip_code = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    no_of_slots = Column(Integer, nullable=True)
    available_slots_per_month = Column(Integer)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)
    client = relationship("Client", foreign_keys=[client_id])