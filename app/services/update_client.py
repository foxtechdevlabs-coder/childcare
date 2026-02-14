from datetime import datetime
from fastapi import HTTPException
from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.crud.user_crud import get_user_details_by_id
from app.crud.role_crud import get_role_name
from app.models.user_models import User
from app.models.client_models import Client
from app.schemas.auth_schemas import AuthResponseDetails
from app.utils.send_mail import send_email
from app.utils.auth_utils import get_hashed_password
from app.utils.generate_code import generate_temp_password

def update_new_client(client_id,request, data,session): 
    try:
        user_id = data.get('id')
        is_email_update = False
        detail = ''
        if get_user_details_by_id(session, client_id, {'mobile': request.mobile}):
            detail += 'mobile'
        if get_user_details_by_id(session, client_id, {'email': request.email}):
            if detail == '':
                detail += 'email'
            else:
                detail += ' & email'
        if detail != '':
            raise HTTPException(status_code=400, detail=detail + ' already exists')
        
        client = session.query(Client).filter(Client.id == client_id).first()
        if not client:
            raise HTTPException(status_code=404, detail="Client not found")   
        
        if client.email != request.email:
            is_email_update = True
            password = generate_temp_password(request.email)
            hashed_password = get_hashed_password(password)

        client.name = request.name
        client.mobile = request.mobile
        client.email = request.email
        client.logo = request.logo
        client.address_line = request.address_line
        client.city = request.city
        client.state = request.state
        client.zip_code = request.zip_code
        client.updated_at = datetime.now()
        client.updated_by = user_id
        session.commit()

        session.query(User).filter(User.user_id == client_id).update({
                                                                    "name": request.name,
                                                                    "mobile": request.mobile,
                                                                    "email": request.email,
                                                                    "password": hashed_password if is_email_update else User.password,
                                                                    "updated_by": data["id"]
                                                                    })
        session.commit()
        session.close()

        if is_email_update:
            to_email=request.email
            subject="Your account email has been updated"
            content=f"""
<html>
  <body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px; margin: 0;">
    <div style="max-width: 600px; background-color: #ffffff; margin: auto; padding: 30px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.05);">
      
      <!-- Logo -->
      <div style="text-align: right;">
        <img src="cid:logoimage" alt="Littlespark Logo" style="height: 40px;" />
      </div>

      <!-- Greeting -->
      <p style="font-size: 16px; color: #333;">Greetings from <strong>Little Sparks Global</strong>,</p>

      <p style="font-size: 16px;">We wanted to inform you that your account email address has been successfully updated.</p>

      <!-- Next Steps -->
      <p style="font-size: 16px;"><strong>To get started:</strong></p>
      <ol style="font-size: 16px; padding-left: 20px;">
        <li>You can now log in using your new email address: <strong>{request.email}</strong></li>
        <li>Your temporary password is: <strong>{password}</strong></li>
        <li>All future communications will be sent to this new email address</li>
        <li>Your account settings and data remain unchanged</li>
      </ol>

      <!-- Login Link -->
      <p style="font-size: 16px; text-align: center; margin: 30px 0;">
        <a href="https://app.littlesparksglobal.com/login" 
           style="display: inline-block; background-color: #1a73e8; color: white; padding: 12px 24px; 
                  text-decoration: none; border-radius: 6px; font-weight: bold;" 
           target="_blank">
          Login to Your Account
        </a>
      </p>

      <!-- Support -->
      <p style="font-size: 16px;">If you have any questions or concerns about this change, please don't hesitate to contact our support team at <a href="mailto:sathish@littlesparksglobal.com" style="color: #1a73e8;">sathish@littlesparksglobal.com</a>.</p>

      <!-- Footer -->
      <p style="font-size: 16px; margin-top: 30px;">
        Thank you for using our website!<br/>
        Best regards,<br/>
        <strong>The Little Sparks Global Team</strong>
      </p>
    </div>
  </body>
</html>
"""
            send_email(to_email,subject,content,app=False)

        return AuthResponseDetails(
            status_code=200,
            message="Client updated successfully",
            result=True
        )
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while updating the client")
    
    finally:
        session.close()