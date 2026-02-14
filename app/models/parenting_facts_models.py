from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, JSON, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class ParentingFact(Base):
    __tablename__ = "parenting_facts"

    id = Column(Integer, primary_key=True, index=True)
    fact = Column(String, nullable=False)

