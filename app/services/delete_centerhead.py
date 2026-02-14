from fastapi import HTTPException
from app.models.centerhead_models import CenterHead

def delete_centerhead_record(centerhead_id,data,session):
    try:
        centerhead = session.query(CenterHead).filter(CenterHead.id == centerhead_id).first()
        if not centerhead:
            return {'message': 'No Center Head record found'}
        
        session.delete(centerhead)
        session.commit()
        return {'message': 'Center Head record deleted successfully'}
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while deleting the center head record")
    
    finally:
        session.close()