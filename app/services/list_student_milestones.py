from fastapi.exceptions import HTTPException
from app.models.milestones_models import Milestones
from app.models.student_milestones_models import StudentMilestones
from app.crud.student_crud import get_student_id

def get_student_milestones(student_id,data,session):
    try:
        milestones = session.query(StudentMilestones).filter(StudentMilestones.student_id==student_id).first()
        if not milestones:
            milestones = session.query(Milestones).all()

            grouped_milestones = {}

            for milestone in milestones:
                if milestone.title not in grouped_milestones:
                    grouped_milestones[milestone.title] = {}

                if milestone.skills_name not in grouped_milestones[milestone.title]:
                    grouped_milestones[milestone.title][milestone.skills_name] = []

                grouped_milestones[milestone.title][milestone.skills_name].append({
                    "id": milestone.id,
                    "age": milestone.age,
                    "skills": milestone.skills,
                    "is_achieved": False
                })
            
            return grouped_milestones
        else:
            milestones = milestones.milestones

        return milestones
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving student milestones")
    finally:
        session.close()