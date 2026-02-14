from fastapi.exceptions import HTTPException
from sqlalchemy.orm import joinedload
from app.models.student_models import Student
from app.models.parents_models import Parent
from app.schemas.student_schemas import StudentRecord,ParentInfo

def get_student_profile(student_id,data,session):
    try:
        student = (
                    session.query(Student)
                    .options(
                        joinedload(Student.parent).joinedload(Parent.client),
                        joinedload(Student.center)
                    )
                    .filter(Student.id == student_id, Student.is_deleted != True)
                    .first()
                 )
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return student
    
    except HTTPException as e:
        raise e

    except Exception as e:
        raise HTTPException(status_code=400, detail="Error fetching student profile")
    
    finally:
        session.close()