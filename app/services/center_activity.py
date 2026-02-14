from fastapi.exceptions import HTTPException
from app.models.center_models import Centers

def update_center_activity(center_id, is_active, data, session):
    try:
        center = session.query(Centers).filter(Centers.id == center_id).first()
        
        if not center:
            raise HTTPException(status_code=404, detail="Center not found")
        
        # Update the center's activity status
        center.is_active = is_active
        center.updated_by = data.get('id')
        session.commit()
        
        return {"message": "Center activity status updated successfully"}
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail=f"An Error occurred")
    finally:
        session.close()
