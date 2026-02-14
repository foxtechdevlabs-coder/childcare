from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64
import bcrypt
from fastapi import HTTPException
from app.models.user_models import User
from app.utils.auth_utils import get_hashed_password

def reset_password_service(request, session):
    try:
        user = session.query(User).filter(User.email == request.email).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
        
        if user.role in [1,2,4]:
            with open("keys/private.pem", "rb") as f:
                private_key = RSA.import_key(f.read())

            cipher = PKCS1_v1_5.new(private_key)
            decoded = base64.b64decode(request.password)
            password = cipher.decrypt(decoded, None)
        else:
            password = request.password
            
        hash_password = get_hashed_password(password)

        user.password = hash_password
        session.commit()

        session.close()

        return {"message": "Password reset successfully."}
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error resetting password")
    finally:
        session.close()
