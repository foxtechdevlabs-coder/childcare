from fastapi import HTTPException
from app.models.announcement_models import Announcement
from app.schemas.auth_schemas import AuthResponseDetails

def delete_announcement_service(aid,data,session):
    try:
        announcement = session.query(Announcement).filter(Announcement.id == aid).first()
        if not announcement:
            raise HTTPException(status_code=404, detail="Announcement not found")
        
        session.delete(announcement)
        session.commit()
        
        return AuthResponseDetails(
            status_code=200,
            message="Announcement deleted successfully",
            result=True
        )

    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while deleting the announcement")
    
    finally:
        session.close()

