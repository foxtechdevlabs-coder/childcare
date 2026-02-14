from fastapi import Depends, Body
from fastapi.routing import APIRouter
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.auth_schemas import Token, RefreshToken, ForgotPasswordRequest, AuthResponseDetails
from app.services.sign_in import user_signin
from app.services.refresh_token import refresh_token_service
from app.services.forgot_password import forgot_password_service
from app.services.reset_password import reset_password_service
from app.services.verify_otp_service import verify_otp_service

auth_router = APIRouter()

@auth_router.get("/crypto-key")
async def get_public_key():
    with open("keys/public.pem", "r") as f:
        pub = f.read()
    return JSONResponse(content={"public_key": pub})

@auth_router.post("/check_info",response_model=Token)
async def login_check(email: str = Body(...), password: str = Body(...), session: Session = Depends(get_db)):
    return user_signin(email,password,session)

@auth_router.post("/refresh_token",response_model=Token)
async def refresh_token(token: RefreshToken, session: Session = Depends(get_db)):
    return refresh_token_service(token.refresh_token,session)

@auth_router.post("/forgot_password", response_model=AuthResponseDetails)
async def forgot_password(email: str, session: Session = Depends(get_db)):
    return forgot_password_service(email, session)

@auth_router.post("/verify_otp", response_model=AuthResponseDetails)
async def verify_otp(email: str, otp_code: int, session: Session = Depends(get_db)):
    return verify_otp_service(email, otp_code, session)

@auth_router.post("/reset_password", response_model=AuthResponseDetails)
async def reset_password(request: ForgotPasswordRequest, session: Session = Depends(get_db)):
    return reset_password_service(request, session)