import uuid
import secrets
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from app.crud.user_crud import get_user_details
from app.crud.role_crud import get_role_name
from app.models.client_models import Client
from app.models.user_models import User
from app.schemas.auth_schemas import AuthResponseDetails
from app.utils.auth_utils import get_hashed_password
from app.utils.generate_id import generate_client_id, generate_user_id
from app.utils.send_mail import send_email
from app.utils.generate_code import generate_temp_password

def create_new_client(request, data, session):
    try:
        user_id = generate_user_id(session)
        client_id = generate_client_id(session)
        password = generate_temp_password(request.email)
        hashed_password = get_hashed_password(password)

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
        
        # Create new client instance
        new_client = Client(
            id=client_id,
            name=request.name,
            mobile=request.mobile,
            email=request.email,
            password=hashed_password,
            role=4,
            logo=request.logo,
            address_line=request.address_line,
            city=request.city,
            state=request.state,
            zip_code=request.zip_code,
            created_by=data.get('id'),
            updated_by=data.get('id')
        )
        
        session.add(new_client)
        session.commit()
        session.refresh(new_client)

        user = User(
            id=user_id,
            user_id=client_id,
            name=request.name,
            mobile=request.mobile,
            email=request.email,
            password=hashed_password,
            role=4,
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

      <p style="font-size: 16px;">We’re excited to have you on board!</p>

      <!-- Steps -->
      <p style="font-size: 16px;"><strong>To get started:</strong></p>
      <ol style="font-size: 16px; padding-left: 20px;">
        <li>Visit the <a href="https://app.littlesparksglobal.com/login" style="color: #1a73e8;" target="_blank">Little Sparks Global Login Page</a>.</li>
        <li>Sign in with:
          <ul style="margin: 10px 0; padding-left: 20px;">
            <li>Email: <strong>{request.email}</strong></li>
            <li>Temporary password: <strong>{password}</strong></li>
          </ul>
        </li>
        <li>Once logged in, click <strong>"Forgot Password"</strong> to create your own secure password.</li>
      </ol>

      <!-- Support -->
      <p style="font-size: 16px;">If you have any questions or need help, feel free to contact our support team at <a href="mailto:sathish@littlesparksglobal.com" style="color: #1a73e8;">sathish@littlesparksglobal.com</a>.</p>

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
        send_email(to_email_id,subject,content,app=False)

        return AuthResponseDetails(
            status=True,
            message="Client created successfully")
        
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=400,
            detail="An error occurred while creating the client"
        )
    finally:
        session.close()