from datetime import datetime
from sqlalchemy import extract
from fastapi.exceptions import HTTPException
from app.crud.student_crud import get_student_id
from app.models.student_attendance_models import StudentAttendance

def get_student_monthly_attendance(month,student_id,data,session):
    try:
        id = data.get('id')
        role = data.get('role')
        month = datetime.strptime(month, "%B %Y")

        if role == 5  and not student_id:
            student = get_student_id(session,id)
            student_id = student.id

        attendance = session.query(StudentAttendance).filter(StudentAttendance.student_id == student_id,
                                                            extract('month', StudentAttendance.date) == month.month,
                                                            extract('year', StudentAttendance.date) == month.year).all()
        
        return attendance
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving student monthly attendance")
    finally:
        session.close()