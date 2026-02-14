from fastapi import HTTPException
from app.models.center_models import Centers
from app.models.centerhead_models import CenterHead

def get_centerhead_record(data,session):
    try:
        id = data.get("id")
        role = data.get("role")

        if role in [1,2]:
            centerheads = session.query(CenterHead).order_by(CenterHead.updated_at.desc()).all()
        elif role == 4:
            centerheads = (session.query(CenterHead)
                        .join(Centers, CenterHead.center_id == Centers.id)
                        .filter(Centers.client_id == id)
                        .order_by(CenterHead.updated_at.desc())
                        .all())

        centerheads_list = []
        for centerhead in centerheads:
            centerheads_list.append({
                "id": centerhead.id,
                "center_id": centerhead.center_id,
                "center_name": centerhead.centers.name,
                "center_type": centerhead.centers.center_type,
                "name": centerhead.name,
                "mobile": centerhead.mobile,
                "email": centerhead.email,
                "date_of_birth": centerhead.date_of_birth,
                "age": centerhead.age,
                "gender": centerhead.gender,
                "address_line": centerhead.address_line,    
                "is_active": centerhead.is_active,
                "city": centerhead.city,
                "state": centerhead.state,
                "zip_code": centerhead.zip_code
                })

        return centerheads_list
    except HTTPException as e:
        raise HTTPException(status_code=400, detail="An error occurred while fetching center head records")
    
    finally:
        session.close()
