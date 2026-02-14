from datetime import datetime
from fastapi.exceptions import HTTPException
from app.models.activity_models import Activity
from app.models.student_models import Student
from app.crud.center_head_crud import get_centerhead_details

def get_students_activity_info(date,data,session):
    role = data.get('role')
    if role != 3:
        raise HTTPException(status_code=403, detail="Access denied. Only center heads can access this endpoint.")
    try:
        user_id = data.get('id')
        center_head = get_centerhead_details(session, {'id': user_id})
        student = session.query(Student).filter(Student.center_id == center_head.center_id, Student.is_deleted==False).all()
        if not student:
            raise HTTPException(status_code=404, detail="No students found for this center head")
        student_activity_list = []
        for student in student:
            activity = session.query(Activity).filter(Activity.student_id == student.id, Activity.date == date).first()
            if activity:
                student_activity = {
                    "student_id": student.id,
                    "name": student.name,
                    "activity_id": activity.id,
                    "activity": True,
                    "date": activity.date,
                    "updated_at": activity.updated_at
                }
            else:
                student_activity = {
                    "student_id": student.id,
                    "name": student.name,
                    "activity_id": None,
                    "activity": False,
                    "date": date
                }
            student_activity_list.append(student_activity)

        student_activity_list.sort(
                                    key=lambda x: x.get("updated_at", None) or datetime.min,
                                    reverse=True
                                  )
        
        return student_activity_list
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving student activities")
    finally:
        session.close()
