from typing import List

from fastapi.exceptions import HTTPException
from sqlalchemy import insert, select

from app.models.parents_models import Parent
from app.models.student_models import Student

def get_parent_details(db, email):
    stmt = select(Parent).filter(Parent.email == email)
    result = db.execute(stmt)
    user = result.scalars().first()
    return user

def get_student_info(db, filter):
    student = db.query(Student).filter_by(**filter).first()
    return student

def get_parent_info(db,filters):
    try:
        parent = db.query(Parent).filter_by(**filters).filter(Parent.is_deleted == False).first()
        return parent
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error Occurred")
    
def get_parent_details_by_id(db,id,filters):
    try:
        parent = db.query(Parent).filter(Parent.id != id).filter_by(**filters).first()
        return parent
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error Occurred")