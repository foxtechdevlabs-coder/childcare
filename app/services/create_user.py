from app.models.user_models import User
from app.schemas.auth_schemas import AuthResponseDetails
from app.crud.user_crud import get_user_details
from fastapi.exceptions import HTTPException
from app.utils.auth_utils import get_hashed_password
from app.utils.generate_id import generate_user_id

def create_new_user(request, data, session):
    try:
        request_details = request.dict()
        user_id = generate_user_id(session)
        hashed_password = get_hashed_password(request.password)
        user_details = request_details.get("user", {})
        if get_user_details(session, {'email': user_details.get('email')}):
            raise HTTPException(status_code=409, detail="Email already Exists")
        if get_user_details(session, {'mobile': user_details.get('mobile')}):
            raise HTTPException(status_code=409, detail="Mobile number already Exists")

        user_instance = User(
            id=user_id,
            user_id=user_id,
            name=request_details.get('name'),
            mobile=request_details.get('mobile'),
            email=request_details.get('email'),
            password=hashed_password,
            role=request_details.get('role'),
            created_by=data.get('id'),
            updated_by=data.get('id')
        )
        session.add(user_instance)
        session.commit()
        session.close()

        AuthResponseDetails.message = " User created!!! "
        return AuthResponseDetails
    except HTTPException:
        raise  
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error creating user")
    finally:
        session.close()