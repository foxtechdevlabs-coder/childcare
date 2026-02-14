import time
from fastapi import HTTPException
from app.models.user_models import User
from app.utils.generate_code import generate_code
from app.utils.send_mail import send_email

def forgot_password_service(email, session):
    try:
        user = session.query(User).filter(User.email == email).first()

        otp_code = generate_code()
        otp_time = round(time.time())

        if not user:
            raise HTTPException(status_code=404, detail="Email not found")
        
        user.otp_code = otp_code
        user.otp_time = otp_time
        session.commit()
        session.refresh(user)
        
        subject = "Password Reset Request"
        content_to_be_sent = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Password Reset - Little Spark</title>
</head>
<body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #eef2f7; padding: 30px; margin: 0;">
  <div style="max-width: 550px; margin: auto; background: #ffffff; padding: 25px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); position: relative;">

    <!-- Inline Logo using CID -->
    <div style="position: absolute; top: 25px; right: 25px;">
      <img src="cid:logoimage" alt="Little Spark Logo" style="height: 40px;">
    </div>

    <p style="font-size: 16px; color: #333;">Hi <strong>{user.name}</strong>,</p>

    <p style="font-size: 15px; color: #555;">
      We’ve received a request to reset your password on <strong>Little Spark</strong>.
      Use the following One-Time Password (OTP) to proceed:
    </p>

    <div style="text-align: center; margin: 30px 0;">
      <span style="font-size: 32px; font-weight: bold; color: #1a73e8; background-color: #f1f5ff; padding: 15px 30px; border-radius: 12px; display: inline-block; letter-spacing: 2px;">
        {otp_code}
      </span>
    </div>

    <p style="font-size: 14px; color: #777;">
      This OTP is valid for <strong>10 minutes</strong>. Please do not share this code with anyone for security reasons.
    </p>

    <p style="font-size: 14px; color: #777;">
      If you did not request a password reset, you can safely ignore this email.
    </p>

    <hr style="margin: 30px 0; border: none; border-top: 1px solid #ddd;">

    <p style="font-size: 14px; color: #999; text-align: center;">
      – The Little Spark Team
    </p>
  </div>
</body>
</html>
"""

        send_email(to_email_id=email, subject=subject, content_to_be_sent=content_to_be_sent, app=False)
        return {"message": "A password reset code has been sent to your email."}
        
    
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"An error occurred")
    finally:
        session.close()
