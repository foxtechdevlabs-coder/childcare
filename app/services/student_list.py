from sqlalchemy import func, or_
from fastapi.exceptions import HTTPException
from app.models.student_models import Student
from app.models.parents_models import Parent
from app.models.center_models import Centers
from app.models.centerhead_models import CenterHead
from app.crud.center_head_crud import get_centerhead_details

def get_student_record(offset,limit,student_name,parent_name,center_name,parent_mobile,parent_email,date_of_birth,city,state,data,session):
    try:
        role = data.get("role")
        total_count = 0
        if role == 1:
            total_count = session.query(func.count(Student.id)).join(Parent, Student.parent_id == Parent.id).filter(Student.is_deleted != True).scalar()
            query = (session.query(Student.id,
                                         Student.name,
                                         Student.parent_id,
                                         Student.date_of_birth,
                                         Student.city,
                                         Student.state,
                                         Student.zip_code,
                                         Parent.id.label("parent_id"),
                                         Parent.name.label("parent_name"),
                                         Parent.mobile.label("parent_mobile"),
                                         Parent.email.label("parent_email"),
                                         Centers.name.label("center_name")
                                         ).join(Centers, Student.center_id == Centers.id)
                                         .join(Parent, Student.parent_id == Parent.id)
                                         .filter(Student.is_deleted != True))
        
        elif role == 3:
            # centerhead = session.query(CenterHead.center_id).filter(CenterHead.id == data.get('id')).first()
            total_count = session.query(func.count(Student.id)).join(Parent, Student.parent_id == Parent.id).join(CenterHead, Student.center_id == CenterHead.center_id).filter(CenterHead.id == data.get('id'),Student.is_deleted != True).scalar()
            query = (session.query(Student.id,
                                         Student.name,
                                         Student.parent_id,
                                         Student.date_of_birth,
                                         Student.city,
                                         Student.state,
                                         Student.zip_code,
                                         Parent.id.label("parent_id"),
                                         Parent.name.label("parent_name"),
                                         Parent.mobile.label("parent_mobile"),
                                         Parent.email.label("parent_email"),
                                         Centers.name.label("center_name")
                                         ).join(Centers, Student.center_id == Centers.id)
                                         .join(Parent, Student.parent_id == Parent.id)
                                         .join(CenterHead, Student.center_id == CenterHead.center_id)
                                         .filter(CenterHead.id == data.get('id'),Student.is_deleted != True))
            
        else:
            return {"total": total_count, "data": []}
        
        if student_name:
            query = query.filter(Student.name.ilike(f"%{student_name}%"))
        if parent_name:
            query = query.filter(Parent.name.ilike(f"%{parent_name}%"))
        if center_name:
            query = query.filter(Centers.name.ilike(f"%{center_name}%"))
        if parent_mobile:
            query = query.filter(Parent.mobile.ilike(f"%{parent_mobile}%"))
        if parent_email:
            query = query.filter(Parent.email.ilike(f"%{parent_email}%"))
        if date_of_birth:
            query = query.filter(Student.date_of_birth.ilike(f"%{date_of_birth}%"))
        if city:
            query = query.filter(Student.city.ilike(f"%{city}%"))
        if state:
            query = query.filter(Student.state.ilike(f"%{state}%"))

        student_list = query.order_by(func.greatest(Student.updated_at, Parent.updated_at).desc()).offset(offset).limit(limit).all()
        
        student_record = []
        for student in student_list:
            student_record.append({
                "id": student.id,
                "name": student.name,
                "date_of_birth": student.date_of_birth,
                "city": student.city,
                "state": student.state,
                "zip_code": student.zip_code,
                "center_name": student.center_name,
                "parent": {
                    "id": student.parent_id,
                    "name": student.parent_name,
                    "mobile": student.parent_mobile,
                    "email": student.parent_email
                }
            })
            
        result = {"total": total_count,
                "data": student_record}
        
        return result
        
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error fetching student records")
    
    finally:
        session.close()