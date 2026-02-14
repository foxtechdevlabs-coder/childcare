from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.core.config import settings
from sqlalchemy.orm import declarative_base

engine = create_engine(settings.DATABASE_URL,
                       pool_size=50,       
                       max_overflow=100,    
                       pool_timeout=30,     
                       pool_recycle=1800,  
                      )

SessionLocal = sessionmaker(bind=engine,expire_on_commit=False)

Base = declarative_base()

def get_db():
    session = SessionLocal(bind=engine)
    try:
        yield session
    finally:
        session.close()