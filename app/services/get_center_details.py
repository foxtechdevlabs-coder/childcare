from fastapi.exceptions import HTTPException
from app.models.center_models import Centers
from app.schemas.center_schemas import CenterHistoryDetails

def list_center_details(center_id,data,session):
    try:
        center = session.query(Centers).filter(Centers.id == center_id).first()
        if not center:
            raise HTTPException(status_code=404, detail="Center not found")
        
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
        
        return center_details
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving center details")
    finally:
        session.close()