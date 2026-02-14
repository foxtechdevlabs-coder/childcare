from pydantic import BaseModel
from typing import Optional

class AuthResponseDetails(BaseModel):
    message : str

class Token(BaseModel):
    is_verified : bool
    jwt_token : str
    refresh_token : str
    email : str
    role : Optional[int] = None
    name : str
    user_id : str
    client_id: Optional[str] = None
    client_name : Optional[str] = None
    center_id: Optional[str] = None
    center_name: Optional[str] = None
    student_list : Optional[list] = None
    logo : Optional[str] = None

class RefreshToken(BaseModel):
    refresh_token: str

class ForgotPasswordRequest(BaseModel):
    email: str
    password: str
    