from sqlalchemy.orm import Session
from app.models.center_models import Centers
from app.schemas.auth_schemas import AuthResponseDetails
from fastapi import HTTPException

def delete_existing_center(center_id, data, session) :
    center = session.query(Centers).filter(Centers.id == center_id).first()
    if not center:
        raise HTTPException(status_code=404, detail="Center not found")
    
    try:
        # Delete the center
        session.delete(center)
        session.commit()
        
        return AuthResponseDetails(
            status_code=200,
            message="Center deleted successfully",
            result=True
        )
    
    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while deleting the center")
    
    finally:
        session.close()