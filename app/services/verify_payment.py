import pytz
from datetime import datetime
from fastapi import HTTPException
from app.models.parent_slots_models import ParentSlots
from app.models.payment_session_models import PaymentSession

from sqlalchemy.orm import Session
import razorpay

razorpay_client = razorpay.Client(auth=("rzp_test_RCG5HgmXwPQZs6", "Dm2d5X4IzPrn2mLz1Zy4gWj1"))

def verify_payment_service(payload, session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        razorpay_client.utility.verify_payment_signature({
            "razorpay_order_id": payload.order_id,
            "razorpay_payment_id": payload.payment_id,
            "razorpay_signature": payload.signature,
        })

        # update booking status
        booking = session.query(ParentSlots).filter(
            ParentSlots.id == payload.booking_id
        ).first()

        if not booking:
            raise HTTPException(status_code=404, detail="Booking not found")

        booking.status = "CONFIRMED"
        booking.updated_at = datetime.now(IST)
        session.commit()

        return {"message": "Payment verified, booking confirmed"}
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error verifying payment")
    finally:
        session.close()