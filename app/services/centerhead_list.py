from fastapi.exceptions import HTTPException
from app.crud.center_head_crud import get_centerhead_details
from app.crud.student_crud import get_students_by_center
from app.schemas.student_schemas import ParentInfo, ClientDetails
from app.schemas.centerhead_schemas import CenterHeadDetails, StudentRecord

def get_centerhead_by_id(center_id, data, session):
    try:
        centerhead = get_centerhead_details(session, {"center_id": center_id})
        students = get_students_by_center(session, center_id)

        if not centerhead:
            raise HTTPException(status_code=404, detail="Center Head not found")
        
        details = CenterHeadDetails(
            id=centerhead.id,
            center_id=centerhead.center_id,
            center_name=centerhead.centers.name,
            name=centerhead.name,
            mobile=centerhead.mobile,
            email=centerhead.email,
            date_of_birth=centerhead.date_of_birth,
            age=centerhead.age,
            gender=centerhead.gender,
            address_line=centerhead.address_line,
            is_active=centerhead.is_active,
            city=centerhead.city,
            state=centerhead.state,
            zip_code=centerhead.zip_code,
            student=[StudentRecord(
                id=student.id,
                name=student.name,
                mother_name=student.mother_name,
                father_name=student.father_name,
                date_of_birth=student.date_of_birth,
                age=student.age,
                gender=student.gender,
                parent=ParentInfo(
                    id=student.parent.id,
                    name=student.parent.name,
                    mobile=student.parent.mobile,
                    email=student.parent.email,
                    company_email=student.parent.company_email,
                    aadhar_card=student.parent.aadhar_card,
                    client=ClientDetails(
                        id=student.parent.client.id,
                        name=student.parent.client.name,
                        logo=student.parent.client.logo
                    ),
                ),
                address_line=student.address_line,
                city=student.city,
                state=student.state,
                zip_code=student.zip_code
            ) for student in students]

        )
        
        session.close()
        return details 
    except HTTPException as e:
        raise e

    except Exception as e:
        raise HTTPException(status_code=400, detail="An unexpected error occurred while retrieving center head information")
    
    finally:
        session.close()