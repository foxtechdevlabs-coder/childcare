from fastapi import HTTPException
from app.models.student_models import Student
from app.models.feedback_models import Feedback

def list_all_feedback(offset,limit,data,session):
    try:
        id = data.get('id')
        role = data.get('role')

        if role == 1:
            feedback_records = session.query(Feedback).order_by(Feedback.created_at.desc()).offset(offset).limit(limit).all()
        elif role == 5:
            feedback_records = session.query(Feedback).filter(Feedback.parent_id == id).order_by(Feedback.created_at.desc()).offset(offset).limit(limit).all()
        else:
            raise HTTPException(status_code=400, detail="Unauthorized access")

        feedback_list = []
        for feedback in feedback_records:
            student = session.query(Student.name).filter(Student.parent_id == feedback.parent_id).first()
            feedback_list.append({
                                'id': feedback.id,
                                'parent_id': feedback.parent_id, 
                                'parent_name': feedback.parent.name, 
                                'student_name': student.name, 
                                'feedback_content': feedback.feedback_content, 
                                'filename': feedback.filename,
                                'attachment': feedback.attachment,
                                'resolved': feedback.resolved,
                                'created_at': feedback.created_at
                                })
            
        return feedback_list
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to retrieve feedback records")
    
    finally:
        session.close()