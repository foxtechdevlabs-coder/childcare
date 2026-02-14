from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64
import bcrypt
from fastapi.exceptions import HTTPException
from app.models.user_models import User
from app.models.client_models import Client
from app.models.parents_models import Parent
from app.models.centerhead_models import CenterHead
from app.models.student_models import Student
from app.crud.user_crud import fetch_user_details
from app.crud.parent_crud import get_parent_details
from app.schemas.auth_schemas import Token
from app.utils.auth_utils import create_access_token, verify_password, create_refresh_token

def user_signin(email,password,session):
    try:
        user_email = fetch_user_details(session,email)
        if user_email and user_email.role in [1,2,4]:
            with open("keys/private.pem", "rb") as f:
                private_key = RSA.import_key(f.read())

            cipher = PKCS1_v1_5.new(private_key)
            decoded = base64.b64decode(password)
            password = cipher.decrypt(decoded, None)

        if user_email:
            result = get_client_logo(session,user_email.user_id,user_email.role)
            if verify_password(password,user_email.password):
                if not user_email.is_active:
                    raise HTTPException(status_code=403, detail="User is not active")

                jwt_token = create_access_token({'id': user_email.user_id, 'name': user_email.name, 'role': user_email.role, 'email': user_email.email, 'created_at': user_email.created_at.isoformat()})
                refresh_token = create_refresh_token({'id': user_email.user_id, 'name': user_email.name, 'role': user_email.role, 'email': user_email.email, 'created_at': user_email.created_at.isoformat()})
                Token.is_verified = True
                Token.jwt_token = jwt_token
                Token.refresh_token = refresh_token
                Token.email = user_email.email
                Token.role = user_email.role
                Token.name = f'{user_email.name}'
                Token.user_id = user_email.user_id
                Token.logo = result['logo']
                Token.client_id =  result['client_id']
                Token.client_name =  result['client_name']
                Token.center_id =  result['center_id']
                Token.center_name =  result['center_name']
                Token.student_list =  result['student_list']
                return Token
            else:
                Token.is_verified = False
                Token.jwt_token = ''
                Token.refresh_token = ''
                Token.email = ''
                Token.role = None
                Token.name = ''
                Token.user_id = ''
                Token.logo = ''
                Token.client_id = ''
                Token.client_name = ''
                Token.center_id = ''
                Token.center_name = ''
                Token.student_list = []
                return Token

        else:
            raise HTTPException(status_code=400, detail=f"Incorrect email or password")
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error signing in")
    finally:
        session.close()

def get_client_logo(session,user_id,role):
    logo, client_name, student_list = '', '', []
    client_id, center_id, center_name = '', '', ''
    if role ==3:
        centerhead = session.query(CenterHead).filter(CenterHead.id == user_id).first()
        if centerhead:
            logo = centerhead.centers.client.logo
            client_id = centerhead.centers.client.id
            client_name = centerhead.centers.client.name
            center_id = centerhead.centers.id
            center_name = centerhead.centers.name

    elif role == 4:
        logo = session.get(Client,user_id).logo

    elif role == 5:
        parent = session.query(Parent).filter(Parent.id == user_id).first()
        logo = parent.client.logo if parent else ''
        client_name = parent.client.name if parent else ''
        students = session.query(Student.id, Student.name).filter(Student.parent_id == user_id, Student.is_deleted != True).all()
        student_list = [{'id': student.id, 'name': student.name} for student in students]

    result = {
        'logo': logo,
        'client_id': client_id,
        'client_name': client_name,
        'center_id': center_id,
        'center_name': center_name,
        'student_list': student_list
    }
    return result
