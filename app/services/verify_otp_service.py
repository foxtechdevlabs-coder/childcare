import time
from fastapi import HTTPException
from app.models.user_models import User

def verify_otp_service(email, otp_code, session):
    try:
        user = session.query(User).filter(User.email == email, User.otp_code == otp_code).first()

        if user and  round(time.time()) - user.otp_time <= 600:
            return {"message": "OTP verified successfully."}
        elif not user:
            raise HTTPException(status_code=400, detail="Invalid OTP.")
        else:
            raise HTTPException(status_code=400, detail="OTP has expired.")
    
    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error Occurred")
    finally:
        session.close()