from fastapi.exceptions import HTTPException
from sqlalchemy.orm import joinedload
from app.models.center_models import Centers
from app.models.student_models import Student
from app.models.parents_models import Parent

def get_center_student_records(client_id,data,session):
    try:
        student = (
                    session.query(Student.id, 
                                  Student.name, 
                                  Student.center_id, 
                                  Parent.name.label("parent_name"),
                                  Parent.email.label("parent_email"),
                                  Parent.mobile.label("parent_mobile"),
                                  Centers.id.label("center_id"),
                                  Centers.name.label("center_name"), 
                                  Centers.city.label("center_city"), 
                                  Centers.state.label("center_state"),
                                  ).join(Centers, Student.center_id == Centers.id)
                                   .join(Parent, Student.parent_id == Parent.id)
                                   .filter(Centers.client_id == client_id, Student.is_deleted == False).all()
                  )   
        
        list_data = []
        for stud in student:
            list_data.append({
                "center_id": stud.center_id,
                "center_name": stud.center_name,
                "center_location": f"{stud.center_city}, {stud.center_state}",
                "student": {
                    "student_id": stud.id,
                    "student_name": stud.name,
                    "parent_name": stud.parent_name,
                    "email": stud.parent_email,
                    "mobile": stud.parent_mobile}
                })  

        return {
                client_id: list_data
               }
    
    except HTTPException:
        raise
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to fetch center student records")
    
    finally:
        session.close()
