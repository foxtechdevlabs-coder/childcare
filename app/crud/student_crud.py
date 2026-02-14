from typing import List

from fastapi.exceptions import HTTPException
from sqlalchemy import insert, select

from app.models.student_models import Student

def get_student_details(db, filters):
    # fetch student details
    try:
        student = db.query(Student).filter_by(**filters).first()
        db.close()
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error Occurred")
    
def get_students_by_center(db, center_id):
    # fetch students by center_id
    try:
        students = db.query(Student).filter(Student.center_id == center_id, Student.is_deleted == False).all()
        return students
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to retrieve students for the specified center")
    
def get_student_id(db, parent_id):
    student = db.query(Student.id, Student.center_id).filter(Student.parent_id == parent_id).first()
    return student

def check_student_aadhar_exists(session, aadhar_number, current_student_id=None):
    query = session.query(Student.id).filter(
        Student.aadhar_card == aadhar_number,
        Student.is_deleted == False
    )

    if current_student_id:  # exclude SAME student
        query = query.filter(Student.id != current_student_id)

    return query.first()