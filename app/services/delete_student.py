from fastapi.exceptions import HTTPException
from app.models.student_models import Student
from app.models.parents_models import Parent
from app.models.user_models import User

def delete_student_record(id,data,session):
    try:

        student = session.query(Student).filter(
                                                Student.id == id,
                                                Student.is_deleted == False
                                                ).first()

        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        

        student.is_deleted = True
        session.add(student)

        parent_id = student.parent_id

        other_student_exists = session.query(Student.id).filter(
                                                                Student.parent_id == parent_id,
                                                                Student.is_deleted == False,
                                                                Student.id != id
                                                               ).first()


        if not other_student_exists:
            session.query(Parent).filter(Parent.id == parent_id).update({"is_deleted": True})
            session.query(User).filter(User.user_id == parent_id).delete()
            
        session.commit()

        return {"message": "Student record deleted successfully"}

    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error deleting student record")
    finally:
        session.close()