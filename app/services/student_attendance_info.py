from datetime import date, datetime
from fastapi.exceptions import HTTPException
from app.crud.student_crud import get_student_details
from app.models.centerhead_models import CenterHead
from app.models.student_models import Student
from app.models.student_attendance_models import StudentAttendance

def student_attendance_info(student_id,att_date,data,session):
    try:
        role = data.get("role")
        if role != 5:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        result = session.query(CenterHead.id.label("center_head_id"),Student.created_at.label("created_at")).join(Student, CenterHead.center_id == Student.center_id).filter(Student.id == student_id).first()

        attendance = session.query(StudentAttendance).filter(StudentAttendance.student_id == student_id,
                                                             StudentAttendance.date == att_date).first()
        
        if result.created_at.date() > att_date:
            attendance = {
                'center_head_id': result.center_head_id,
                'student_id': student_id,
                'date': att_date,
                'check_in_status': None,
                'check_in_time': None,
                'check_out_status': None,
                'check_out_time': None
            }
            return attendance
        
        elif not attendance:
            new_instance = StudentAttendance(
                center_head_id=result.center_head_id,
                student_id=student_id,
                date=att_date,
                check_in_status=False,
                check_in_time=None,
                check_out_status=False,
                check_out_time=None
            )
            session.add(new_instance)
            session.commit()

            return new_instance
        else:
            return attendance
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving student attendance")
    finally:
        session.close()