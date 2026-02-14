from fastapi import HTTPException, status
from jose import jwt, JWTError
from app.core.config import settings
from app.schemas.auth_schemas import Token
from app.services.sign_in import get_client_logo
from app.utils.auth_utils import create_access_token

def refresh_token_service(token,session):
    try:
        payload = jwt.decode(token, settings.REFRESH_SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = payload.get("id")
        name = payload.get("name")
        role = payload.get("role")
        email = payload.get("email")
        created_at = payload.get("created_at")

        if not user_id or not name or not role or not email:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token payload"
            )

        # Create a new access token
        new_access_token = create_access_token({"id": user_id, "name": name, "role": role, "email": email, 'created_at': created_at})
        result = get_client_logo(session,user_id,role)

        Token.is_verified = True
        Token.jwt_token = new_access_token
        Token.refresh_token = token
        Token.user_id = user_id
        Token.email = email
        Token.name = name
        Token.role = role
        Token.logo = result['logo']
        Token.client_id =  result['client_id']
        Token.client_name =  result['client_name']
        Token.center_id =  result['center_id']
        Token.center_name =  result['center_name']
        Token.student_list =  result['student_list']

        return Token

    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )