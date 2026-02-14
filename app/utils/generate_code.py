import re
from random import randint
from zoneinfo import ZoneInfo
from datetime import datetime, timezone
from fastapi.exceptions import HTTPException

def generate_code():
    try:
        otp_code = randint(100000, 999999)
        return otp_code
    except Exception as e:
        raise HTTPException(status_code=400, detail='Not able to generate OTP')
    
def generate_temp_password(email: str) -> str:
    username = email.split('@')[0]
    name = re.sub(r'[^a-zA-Z]', '', username)
    random_digits = str(randint(100000, 999999))
    return f"{name}{random_digits}"

def convert_to_ist(dt):
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt.replace("Z", "+00:00")).replace(tzinfo=timezone.utc)
    ist_time = dt.astimezone(ZoneInfo("Asia/Kolkata"))
    return ist_time.strftime("%d-%m-%Y, %I:%M %p")

def ist_date_time(dt):
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt.replace("Z", "+00:00")).replace(tzinfo=timezone.utc)
    elif dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    ist_time = dt.astimezone(ZoneInfo("Asia/Kolkata"))
    
    date_str = ist_time.strftime("%d-%m-%Y")
    time_str = ist_time.strftime("%I:%M %p")

    return date_str, time_str

