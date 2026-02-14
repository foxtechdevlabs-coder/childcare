from sqlalchemy import func
from fastapi.exceptions import HTTPException
from app.models.student_models import Student
from app.models.parents_models import Parent
from app.crud.center_head_crud import get_centerhead_details

def fetch_student_list(data,session):
    try:
        id = data.get("id")
        role = data.get("role")

        if role == 3:
            centerhead = get_centerhead_details(session, {"id": id})
            student_list = session.query(Student.id, Student.name).join(Parent, Student.parent_id == Parent.id).filter(Student.center_id==centerhead.center_id, Student.is_deleted != True).order_by(func.greatest(Student.name).asc()).all()

        else:
            student_list = session.query(Student.id, Student.name).join(Parent, Student.parent_id == Parent.id).filter(Student.is_deleted != True).order_by(func.greatest(Student.updated_at, Parent.updated_at).desc()).all()
        
        return student_list
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error fetching students")
    finally:
        session.close()
