from fastapi.exceptions import HTTPException
from app.models.activity_models import Activity
from app.schemas.auth_schemas import AuthResponseDetails

def create_new_activity(request, data, session):
    try:
        user_id = data.get('id') if hasattr(data, 'get') else "system"
        new_activity = Activity(
            student_id=request.student_id,
            body_temperature=request.body_temperature,
            date=request.date,
            yesterday_condition=request.yesterday_condition,
            good_sleep=request.good_sleep,
            had_breakfast=request.had_breakfast,
            meals=request.meals.dict() if hasattr(request.meals, "dict") else request.meals,
            nap=request.nap,
            mood=request.mood,
            reminders=request.reminders.dict() if hasattr(request.reminders, "dict") else request.reminders,
            time_in=request.time_in,
            time_out=request.time_out,
            supervisor_signature=request.supervisor_signature,
            created_by=user_id,
            updated_by=user_id,
        )
        session.add(new_activity)
        session.commit()
        session.refresh(new_activity)
        return AuthResponseDetails(
            status_code=200,
            message="Activity created successfully",
            result=True
        )
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while creating the activity")
    finally:
        session.close()