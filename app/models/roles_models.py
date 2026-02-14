from sqlalchemy import Column,Integer,String
from app.core.db import Base

class Role(Base):
    __tablename__ = 'role'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    roles = Column(String, nullable=False)