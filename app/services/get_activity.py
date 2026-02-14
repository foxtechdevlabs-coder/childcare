from fastapi.exceptions import HTTPException
from app.models.activity_models import Activity
from app.models.student_models import Student
from app.models.student_attendance_models import StudentAttendance

def get_activity_info(student_id,activity_id,date,data,session):
    role = data.get("role")
    try:
        if activity_id:
            activity = session.query(Activity).filter(Activity.id == activity_id).first()

        elif date:
            if role == 5:
                activity = session.query(Activity).join(Activity.student).filter(Activity.student_id == student_id, Activity.date == date).first()
            else:
                raise HTTPException(status_code=403, detail="You are not authorized to access this resource.")
            
        else:
            raise HTTPException(status_code=400, detail="Either activity_id or date must be provided.")

        if activity:
            attendance = session.query(StudentAttendance).filter(StudentAttendance.student_id == activity.student_id, StudentAttendance.date == activity.date).first()
            
            if attendance:
                activity.time_in = str(attendance.check_in_time)
                activity.time_out = str(attendance.check_out_time)
                session.commit()
                session.close()
        else:
            return {'message': 'No Activity Found'}

        return activity
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving activity")
    finally:
        session.close()