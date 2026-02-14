from fastapi.exceptions import HTTPException
from app.crud.dashboard_crud import get_students_count_by_center
from app.crud.dashboard_crud import get_centerheads_count_by_center
from app.models.center_models import Centers
from app.models.student_models import Student
from app.models.centerhead_models import CenterHead

def client_dashboard_details(data, session):
    try:
        client_id = data.get("id")
        role = data.get("role")

        if role != 4:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        centers = session.query(Centers).filter(Centers.client_id == client_id).all()

        client_dashboard_list = []

        for center in centers:
            student_count = get_students_count_by_center(session,center.id)
            centerhead_count = get_centerheads_count_by_center(session, center.id)
            center_data = {
                'id': center.id,
                'name': center.name,
                'center_type': center.center_type,
                'mobile': center.mobile,
                'email': center.email,
                'address_line': center.address_line,
                'city': center.city,
                'state': center.state,
                'zip_code': center.zip_code,
                'centerhead_name': centerhead_count.get('centerhead_name'),
                'student_count': student_count,
                'centerhead_count': centerhead_count.get('centerhead_count'),
                'student_present_count': centerhead_count.get('student_present_count'),
                'centerhead_present_count': centerhead_count.get('centerhead_present_count')
            }
            client_dashboard_list.append(center_data)
        
        return client_dashboard_list

    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to fetch client dashboard details")
    finally:
        session.close()