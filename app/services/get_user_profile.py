from fastapi.exceptions import HTTPException
from app.models.centerhead_models import CenterHead
from app.models.student_models import Student
from app.schemas.user_schemas import UserProfile, StudentProfile
from app.schemas.student_schemas import ParentInfo, ClientDetails
 
def user_profile(student_id,data,session):
    try:
        user_id = data.get("id")
        role = data.get("role")
        if role == 3:
            user = session.query(CenterHead).filter(CenterHead.id == user_id).first()

            user_data = UserProfile(
            id=user.id,
            name=user.name,
            date_of_birth=user.date_of_birth,
            age=user.age,
            mobile=user.mobile,
            email=user.email,
            center_name=user.centers.name,
            address_line=user.address_line,
            city=user.city,
            state=user.state,
            zip_code=user.zip_code,
            created_at=user.created_at,
            updated_at=user.updated_at,
            created_by=user.created_by,
            updated_by=user.updated_by
        )
            
        elif role == 5 and student_id:
            user = session.query(Student).filter(Student.id == student_id, Student.parent_id == user_id, Student.is_deleted != True).first()

            user_data = StudentProfile(
            id=user.id,
            name=user.name,
            father_name=user.father_name,
            mother_name=user.mother_name,
            date_of_birth=user.date_of_birth,
            age=user.age,
            center_name=user.center.name,
            parent = ParentInfo(
                            id=user.parent.id,
                            name=user.parent.name,
                            mobile=user.parent.mobile,
                            email=user.parent.email,
                            company_email=user.parent.company_email,
                            aadhar_card=user.parent.aadhar_card,
                            client=ClientDetails(
                            id=user.parent.client.id,
                            name=user.parent.client.name,
                            logo=user.parent.client.logo
                            ),
                        ))
        else:
            raise HTTPException(status_code=403, detail="Unauthorized access")
            
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
       
        return user_data
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error fetching user profile")
    finally:
        session.close()