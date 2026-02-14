from sqlalchemy.orm import Session
from app.models.center_models import Centers
from app.schemas.center_schemas import CenterHistoryDetails

def list_center_history(data, session):

    centers = session.query(Centers).order_by(Centers.updated_at.desc()).all()
    center_history = [
        CenterHistoryDetails(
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
        ) for center in centers
    ]
    
    return center_history