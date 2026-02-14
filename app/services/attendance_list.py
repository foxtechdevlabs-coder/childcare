from datetime import date
from fastapi.exceptions import HTTPException
from app.models.centerhead_models import CenterHead
from app.models.centerhead_attendance_models import CenterHeadAttendance
from app.models.student_attendance_models import StudentAttendance
from app.models.student_models import Student

def get_attendance_list(role,data,session):
    try:
        attendance_count = 0
        total_count = 0

        if role == 3:
            attendance_count = session.query(CenterHeadAttendance).filter(CenterHeadAttendance.date == date.today(), CenterHeadAttendance.check_in_status == True).count()
            total_count = session.query(CenterHead).count()

        elif role == 5:
            attendance_count = session.query(StudentAttendance).filter(StudentAttendance.date == date.today(), StudentAttendance.check_in_status == True).count()
            total_count = session.query(Student).filter(Student.is_deleted != True).count()
        
        details = {
                    "actual_count": total_count,
                    "present_count": attendance_count
                  }

        return details
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail="An unexpected error occurred while fetching attendance")
    finally:
        session.close()
  