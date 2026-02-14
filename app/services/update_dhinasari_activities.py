from datetime import date
from fastapi.exceptions import HTTPException
from app.models.dhinasari_activity_models import DhinasariActivity

def update_dhinasari(request,data,session):
    try:
        id = data.get("id")
        activity = session.query(DhinasariActivity).filter(DhinasariActivity.centerhead_id == id, DhinasariActivity.date == date.today()).first()

        if not activity:
            raise HTTPException(status_code=404, detail="No activities found for today")

        # Update the existing activities
        activity.activity = request.activities
        activity.updated_by = id

        session.commit()
        session.refresh(activity)

        return {"message": "Dhinasari activities updated successfully"}
    
    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"An error occurred while updating Dhinasari activities")
    
    finally:
        session.close()