
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Admission, Visitor, Notification

router = APIRouter(
    prefix="/api/family/dashboard",
    tags=["Family Dashboard"]
)


@router.get("/{resident_id}")
def dashboard_overview(
    resident_id: int,
    db: Session = Depends(get_db)
):

    resident = db.query(Admission).filter(
        Admission.id == resident_id
    ).first()

    if not resident:
        return {"message": "Resident not found"}

    total_visits = db.query(Visitor).filter(
        Visitor.resident == resident.fullName
    ).count()

    notifications = db.query(Notification).filter(
        Notification.resident_id == resident_id
    ).count()

    return {
        "residentName": resident.fullName,
        "age": resident.age,
        "roomNumber": resident.allocatedRoom,
        "totalVisits": total_visits,
        "notifications": notifications
    }

@router.get("/notifications/{resident_id}")
def get_notifications(
    resident_id: int,
    db: Session = Depends(get_db)
):

    notifications = db.query(Notification).filter(
        Notification.resident_id == resident_id
    ).all()

    return [
        {
            "id": n.id,
            "message": n.message,
            "status": n.status
        }
        for n in notifications
    ]

from models import Message
from pydantic import BaseModel


class MessageRequest(BaseModel):
    resident_id: int
    sender: str
    message: str


@router.post("/messages")
def send_message(
    data: MessageRequest,
    db: Session = Depends(get_db)
):

    new_message = Message(
        resident_id=data.resident_id,
        sender=data.sender,
        message=data.message
    )

    db.add(new_message)
    db.commit()

    return {
        "message": "Message sent successfully"
    }


@router.get("/messages/{resident_id}")
def get_messages(
    resident_id: int,
    db: Session = Depends(get_db)
):

    messages = db.query(Message).filter(
        Message.resident_id == resident_id
    ).all()

    return [
        {
            "sender": m.sender,
            "message": m.message
        }
        for m in messages
    ]

@router.get("/profile/{resident_id}")
def get_family_profile(
    resident_id: int,
    db: Session = Depends(get_db)
):

    resident = db.query(Admission).filter(
        Admission.id == resident_id
    ).first()

    if not resident:
        return {"message": "Resident not found"}

    return {
        "residentName": resident.fullName,
        "residentAge": resident.age,
        "roomNumber": resident.allocatedRoom
    }


@router.post("/logout")
def logout():

    return {
        "message": "Logout successful. Clear token on frontend."
    }
