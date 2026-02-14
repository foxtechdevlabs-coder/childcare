from datetime import date
from sqlalchemy import func, case
from fastapi.exceptions import HTTPException
from app.crud.center_head_crud import get_center_id
from app.models.student_models import Student
from app.models.student_attendance_models import StudentAttendance
from app.models.dhinasari_activity_models import DhinasariActivity

def centerhead_dashboard_details(data,session):
    try:
        id = data.get('id')
        role = data.get('role')

        if role != 3:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        center_id = get_center_id(session,id)
        student_count = session.query(Student).filter(Student.center_id == center_id.center_id, Student.is_deleted != True).count()

        attendance_counts = session.query(
                                        func.count(case(
                                            (StudentAttendance.check_in_time != None, 1)
                                        )).label("checked_in"),
                                        
                                        func.count(case(
                                            (StudentAttendance.check_out_time != None, 1)
                                        )).label("checked_out"),

                                        func.count(case(
                                            (StudentAttendance.check_in_time == None, 1)
                                        )).label("pending")).filter(StudentAttendance.center_head_id == id, StudentAttendance.date == date.today()).first()
        
        daily_activities = session.query(DhinasariActivity).filter(DhinasariActivity.centerhead_id == id, DhinasariActivity.date == date.today()).first()
        completed = [activity for activity in daily_activities.activity if activity['status'] == 'Completed'] if daily_activities else []

        dashboard_details = {
                            'student_count': student_count,
                            'checkin_count': attendance_counts.checked_in,
                            'checkout_count': attendance_counts.checked_out,
                            'pending_count': attendance_counts.pending,
                            'latest_completed_activities': completed[-2:]
                            }
        
        return dashboard_details
    
    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to fetch centerhead dashboard details")
    
    finally:
        session.close()