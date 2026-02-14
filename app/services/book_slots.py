import pytz
from datetime import datetime
from fastapi import HTTPException
from app.models.student_models import Student
from app.models.center_models import Centers
from app.models.parent_slots_models import ParentSlots
from app.models.payment_session_models import PaymentSession

from sqlalchemy.orm import Session
import razorpay

razorpay_client = razorpay.Client(auth=("rzp_test_RCG5HgmXwPQZs6", "Dm2d5X4IzPrn2mLz1Zy4gWj1"))

def slots_booking_service(request,data,session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        parent_id = data.get('id')

        slot_amount = 0
        if request.slot_session == 1:
            slot_session = session.query(PaymentSession).filter(PaymentSession.id == 1).first()
        elif request.slot_session == 2:
            slot_session = session.query(PaymentSession).filter(PaymentSession.id == 2).first()
        
        slot_amount = request.booked_slot_count * slot_session.amount if slot_session else 0

        # Create new booking
        new_booking = ParentSlots(
                parent_id=parent_id,
                center_id=request.center_id,
                total_slots=request.total_slots,
                booked_slot_count=request.booked_slot_count,
                booked_date=request.booked_date,
                slot_session=request.slot_session,
                slot_amount=slot_amount,
                created_at=datetime.now(IST),
                updated_at=datetime.now(IST)
                )

        session.add(new_booking)
        session.commit()

        return {"message": "Slots booked successfully"}

    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail="Error booking slots")
    finally:
        session.close()
    
def slot_reservation(request, data, session):
    try:
        id = data.get("id")
        center = (
                    session.query(Centers.center_type)
                    .join(Student, Student.center_id == Centers.id)
                    .filter(Student.parent_id == id)
                    .first()
                 )
        if center.center_type.lower() == "captive":
            return captive_booking_service(request, data, session)
        elif center.center_type.lower() == "aggregate":
            return aggregate_booking_intent_service(request, data, session)
        else:
            raise HTTPException(status_code=400, detail="Invalid model_type")
    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail="Error booking slots")
    finally:
        session.close()

# ---------------- Common Booking ----------------
def create_booking_record(request, data, session: Session, slot_amount: int, status="BOOKED"):
    IST = pytz.timezone("Asia/Kolkata")
    parent_id = data.get("id")

    booking = ParentSlots(
        parent_id=parent_id,
        center_id=request.center_id,
        total_slots=request.total_slots,
        booked_slot_count=request.booked_slot_count,
        booked_date=request.booked_date,
        slot_session=request.slot_session,
        slot_amount=slot_amount,
        status=status,
        created_at=datetime.now(IST),
        updated_at=datetime.now(IST),
    )

    session.add(booking)
    session.commit()
    session.refresh(booking)
    return booking

# ---------------- Captive Flow ----------------
def captive_booking_service(request, data, session: Session):
    slot_session = session.query(PaymentSession).filter(
        PaymentSession.id == request.slot_session
    ).first()

    slot_amount = request.booked_slot_count * slot_session.amount if slot_session else 0
    booking = create_booking_record(request, data, session, slot_amount, status="BOOKED")

    return {"message": "Slots booked successfully", "booking_id": booking.id, "center_type": "Captive"}

# ---------------- Aggregate Flow ----------------
def aggregate_booking_intent_service(request, data, session: Session):
    slot_session = session.query(PaymentSession).filter(
        PaymentSession.id == request.slot_session
    ).first()

    slot_amount = request.booked_slot_count * slot_session.amount if slot_session else 0

    # Razorpay order creation
    order = razorpay_client.order.create({
        "amount": slot_amount * 100,  # in paise
        "currency": "INR",
        "receipt": f"booking_{data.get('id')}_{datetime.now().timestamp()}",
        "payment_capture": 1,
    })

    booking = create_booking_record(request, data, session, slot_amount, status="BOOKED")

    # return {
    #     "message": "Payment pending, complete the payment to confirm booking",
    #     "order_id": order["id"],
    #     "amount": slot_amount,
    #     "currency": "INR",
    #     "booking_id": booking.id,
    # }
    return {"message": "Slots booked successfully", "booking_id": booking.id, "center_type": "Aggregate"}