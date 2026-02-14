from fastapi.exceptions import HTTPException
from fastapi.encoders import jsonable_encoder
from app.models.student_milestones_models import StudentMilestones

def update_student_milestone(request,data,session):
    try:
        id = data.get('id')
        role = data.get('role')

        if role != 3:
            raise HTTPException(status_code=403, detail="Access denied for this role")

        existing_student = session.query(StudentMilestones).filter(StudentMilestones.student_id == request.student_id).first()
        if existing_student:
            existing_student.center_head_id = id
            existing_student.student_id = request.student_id
            existing_student.milestones = jsonable_encoder(request.milestone)
            session.commit()
        else:
            new_instance = StudentMilestones(
                center_head_id = id,
                student_id = request.student_id,
                milestones = jsonable_encoder(request.milestone)
            )
            session.add(new_instance)
            session.commit()

        return {'message': 'Student milestone successfully updated'}
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error updating student milestone")
    finally:
        session.close()