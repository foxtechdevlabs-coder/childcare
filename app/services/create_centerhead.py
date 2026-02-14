from sqlalchemy import or_
from fastapi import HTTPException
from app.crud.user_crud import get_user_details
from app.crud.role_crud import get_role_name
from app.models.user_models import User
from app.models.centerhead_models import CenterHead
from app.utils.generate_id import generate_centerhead_id, generate_user_id
from app.utils.auth_utils import get_hashed_password
from app.utils.send_mail import send_email
from app.utils.generate_code import generate_temp_password

def create_new_centerhead(request,data,session):
    try:
        user_id = generate_user_id(session)
        password = generate_temp_password(request.email)
        hash_password = get_hashed_password(password)
        centerhead_id = generate_centerhead_id(session)

        detail = ''
        if get_user_details(session, {'mobile': request.mobile}):
            detail += 'mobile'
        if get_user_details(session, {'email': request.email}):
            if detail == '':
                detail += 'email'
            else:
                detail += ' & email'
        if detail != '':
            raise HTTPException(status_code=400, detail=detail + ' already exists')
        
        new_centerhead = CenterHead(
            id=centerhead_id,
            center_id=request.center_id,
            role=3,
            name=request.name,
            email=request.email,
            password=hash_password,
            date_of_birth=request.date_of_birth,
            age=request.age,
            gender=request.gender,
            mobile=request.mobile,
            address_line=request.address.address_line,
            city=request.address.city,  
            state=request.address.state,
            zip_code=request.address.zip_code,
            created_by=data.get('id'),
            updated_by=data.get('id')
        )
        
        session.add(new_centerhead)
        session.commit()

        user = User(
            id=user_id,
            user_id=centerhead_id,
            name=request.name,
            mobile=request.mobile,
            email=request.email,
            password=hash_password,
            role=3,
            created_by=data.get('id'),
            updated_by=data.get('id')
        )
        session.add(user)
        session.commit()
        session.refresh(user)

        to_email_id=request.email
        subject = "Welcome to Little Sparks Global – Your Account is Ready!"
        content = f"""
<html>
  <body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px; margin: 0;">
    <div style="max-width: 600px; background-color: #ffffff; margin: auto; padding: 30px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.05);">
      
      <!-- Logo -->
      <div style="text-align: right;">
        <img src="cid:logoimage" alt="Littlespark Logo" style="height: 40px;" />
      </div>
      
      <!-- Greeting -->
      <p style="font-size: 16px; color: #333;">Greetings from <strong>Little Sparks Global</strong>,</p>
      
      <p style="font-size: 16px;">We're excited to have you on board!</p>
      
      <!-- Steps -->
      <p style="font-size: 16px;"><strong>To get started:</strong></p>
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
        <li>Open the app and enter the following credentials:
          <ul style="margin: 10px 0; padding-left: 20px;">
            <li>Email: <strong>{request.email}</strong></li>
            <li>Temporary password: <strong>{password}</strong></li>
          </ul>
        </li>
        <li>After logging in, tap on <strong>"Forgot Password"</strong> to set your new password.</li>
      </ol>
      
      <!-- Support -->
      <p style="font-size: 16px;">If you need any assistance, feel free to contact our support team at <a href="mailto:sathish@littlesparksglobal.com" style="color: #1a73e8;">sathish@littlesparksglobal.com</a>.</p>
      
      <!-- Footer -->
      <p style="font-size: 16px; margin-top: 30px;">
        Welcome aboard!<br/>
        Warm regards,<br/>
        <strong>The Little Sparks Global Team</strong>
      </p>
    </div>
  </body>
</html>
"""
        send_email(to_email_id,subject,content)
        
        return {"message": "Center head created successfully."}
    
    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error creating center head")
    finally:
        session.close()
