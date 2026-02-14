from fastapi.exceptions import HTTPException
from app.models.center_models import Centers
from app.models.centerhead_models import CenterHead

def center_list_service(center_head, data, session):
    try:
        if center_head:
            centerhead = (
                session.query(Centers)
                .filter(
                    session.query(CenterHead)
                    .filter(CenterHead.center_id == Centers.id)
                    .exists()
                )
                .all()
            )

        else:
            centerhead = (
                session.query(Centers)
                .filter(
                    ~session.query(CenterHead)
                    .filter(CenterHead.center_id == Centers.id)
                    .exists()
                )
                .all()
            )
        
        center_list = [{'client_id': center.client_id,
                        'center_id': center.id,
                        'center_name': center.name,
                        'center_location': f'{center.city}, {center.state}'} for center in centerhead]
        
        return center_list
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to retrieve centers list")
    
    finally:
        session.close()
