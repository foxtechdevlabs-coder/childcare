from fastapi import HTTPException
from app.models.center_models import Centers
from app.schemas.center_schemas import CenterHistoryDetails

def get_center_records(client_id,data,session):
    try:
        centers = session.query(Centers).filter(Centers.client_id == client_id).all()
        
        list_center = []

        for center in centers:
            center_details = CenterHistoryDetails(
                id=center.id,
                client_id=center.client_id,
                client_name=center.client.name,
                name=center.name,
                center_type=center.center_type,
                mobile=center.mobile,
                email=center.email,
                no_of_slots = center.no_of_slots,
                available_slots_per_month = center.available_slots_per_month,
                address_line=center.address_line,
                city=center.city,
                state=center.state,
                zip_code=center.zip_code,
                is_active=center.is_active,
                created_at=center.created_at,
                updated_at=center.updated_at
            )
        list_center.append(center_details)
        return list_center
    
    except HTTPException as e:
        raise HTTPException(status_code=400, detail="An error occurred while fetching center records")
    
    finally:
        session.close()