import pytz
from datetime import date, datetime
from fastapi.exceptions import HTTPException
from app.models.student_attendance_models import StudentAttendance
from app.schemas.auth_schemas import AuthResponseDetails

def student_attendance(student_id,status,data,session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        role = data.get("role")
        
        if role != 3:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        attendance = session.query(StudentAttendance).filter(StudentAttendance.student_id == student_id,
                                                             StudentAttendance.date == date.today()).first()
        if status and attendance:      
            attendance.check_in_status = True
            attendance.check_in_time = datetime.now(IST).time()

        elif not status and attendance:
            attendance.check_out_status = True
            attendance.check_out_time = datetime.now(IST).time()
        
        else:
            raise HTTPException(status_code=400, detail="Attendance record not found for today")
        
        session.commit()
        session.refresh(attendance)

        AuthResponseDetails.message = "Check-in successful" if status else "Check-out successful"
        return AuthResponseDetails
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error updating student attendance")
    finally:
        session.close()