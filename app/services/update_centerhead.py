from sqlalchemy import or_
from fastapi import HTTPException
from app.crud.user_crud import get_user_details_by_id
from app.crud.role_crud import get_role_name
from app.models.centerhead_models import CenterHead
from app.models.user_models import User
from app.utils.send_mail import send_email
from app.utils.auth_utils import get_hashed_password
from app.utils.generate_code import generate_temp_password

def update_centerhead_record(centerhead_id,request,data,session):
    try:
        is_email_update = False
        if get_user_details_by_id(session, centerhead_id, {'mobile': request.mobile}):
            raise HTTPException(status_code=400, detail= 'Mobile Number already exists')
        
        centerhead = session.query(CenterHead).filter(CenterHead.id == centerhead_id).first()
        if not centerhead:
            raise HTTPException(status_code=404, detail="Center Head not found")
        
        if centerhead.email != request.email:
            is_email_update = True
            password = generate_temp_password(request.email)
            hashed_password = get_hashed_password(password)

        # Update center head details
        centerhead.name = request.name if request.name else centerhead.name
        centerhead.date_of_birth = request.date_of_birth if request.date_of_birth else centerhead.date_of_birth
        centerhead.age = request.age if request.age else centerhead.age
        centerhead.gender = request.gender if request.gender else centerhead.gender
        centerhead.email = request.email if request.email else centerhead.email
        centerhead.address_line = request.address.address_line if request.address.address_line else centerhead.address_line
        centerhead.city = request.address.city if request.address.city else centerhead.city
        centerhead.state = request.address.state if request.address.state else centerhead.state
        centerhead.zip_code = request.address.zip_code if request.address.zip_code else centerhead.zip_code
        centerhead.mobile = request.mobile if request.mobile else centerhead.mobile
        centerhead.center_id = request.center_id if request.center_id else centerhead.center_id
        centerhead.updated_by = data["id"]

        session.commit()

        session.query(User).filter(User.user_id == centerhead_id).update({
                                                                        "name": request.name,
                                                                        "mobile": request.mobile,
                                                                        "email": request.email,
                                                                        "password": hashed_password if is_email_update else User.password,
                                                                        "updated_by": data["id"]
                                                                        })
        session.commit()
        session.close()
        
        if is_email_update:
            to_email_id = request.email
            subject = "Your Center Head Account Email Has Been Updated"
            content = f"""
<html>
<body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px; margin: 0;">
<div style="max-width: 600px; background-color: #ffffff; margin: auto; padding: 30px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.05);">

<div style="text-align: right;">
<img src="cid:logoimage" alt="Littlespark Logo" style="height: 40px;" />
</div>

<p style="font-size: 16px; color: #333;">Greetings from <strong>Little Sparks Global</strong>,</p>

<p style="font-size: 16px;">Your Center Head account email address has been successfully updated.</p>

<div style="background-color: #f8f9fa; padding: 20px; border-radius: 6px; margin: 20px 0; border-left: 4px solid #1a73e8;">
<p style="font-size: 16px; margin: 0;"><strong>Account Update Summary:</strong></p>
<ul style="font-size: 16px; margin: 10px 0; padding-left: 20px;">
<li>New email address: <strong>{request.email}</strong></li>
<li>A new temporary password has been generated for security</li>
</ul>
</div>

<p style="font-size: 16px;"><strong>To access your account with the new email:</strong></p>
<ol style="font-size: 16px; padding-left: 20px;">
<li>Download the <strong>Little Sparks Global</strong> mobile app from the Google Play Store or Apple App Store:
<div style="margin: 15px 0; text-align: left;">
<a href="https://play.google.com/store/apps/details?id=com.app.littlesparks" target="_blank" style="text-decoration: none; margin-right: 10px;">
<img src="cid:google_play_badge" alt="Get it on Google Play" style="height: 40px; vertical-align: middle;" />
</a>
<a href="https://apps.apple.com/in/app/little-sparks/id6752648275" target="_blank" style="text-decoration: none;">
<img src="cid:app_store_badge" alt="Download on the App Store" style="height: 40px; vertical-align: middle;" />
</a>
</div>
</li>
<li>Open the app and sign in with:
<ul style="margin: 10px 0; padding-left: 20px;">
<li>Email: <strong>{request.email}</strong></li>
<li>Temporary password: <strong>{password}</strong></li>
</ul>
</li>
<li>After logging in, tap on <strong>"Forgot Password"</strong> to create your own secure password.</li>
</ol>

<div style="background-color: #fff3cd; padding: 15px; border-radius: 6px; margin: 20px 0; border: 1px solid #ffeaa7;">
<p style="font-size: 14px; margin: 0; color: #856404;">
<strong>Security Notice:</strong> If you did not request this email change, please contact our support team immediately.
</p>
</div>

<p style="font-size: 16px;">If you need any assistance or have concerns about this change, feel free to contact our support team at <a href="mailto:sathish@littlesparksglobal.com" style="color: #1a73e8;">sathish@littlesparksglobal.com</a>.</p>

<p style="font-size: 16px; margin-top: 30px;">
Thank you for your continued partnership!<br/>
Best regards,<br/>
<strong>The Little Sparks Global Team</strong>
</p>
</div>
</body>
</html>
"""
        
            send_email(to_email_id,subject,content)
        return {'message': 'Center Head record updated successfully'}
    
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="An error occurred while updating the center head record")
    finally:
        session.close()