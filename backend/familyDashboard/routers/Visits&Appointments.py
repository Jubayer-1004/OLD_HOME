
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import date

from database import get_db
from models import Visitor, Appointment

router = APIRouter(
    prefix="/api/family",
    tags=["Visits and Appointments"]
)


class VisitRequest(BaseModel):
    name: str
    email: str
    phone: str
    resident: str
    relationship: str
    visitDate: str
    visitTime: str
    purpose: str


@router.post("/visits")
def book_visit(
    data: VisitRequest,
    db: Session = Depends(get_db)
):

    visit = Visitor(
        visitorId="VIS-" + str(
            (db.query(Visitor).count() or 0) + 1
        ),
        name=data.name,
        email=data.email,
        phone=data.phone,
        resident=data.resident,
        relationship=data.relationship,
        visitDate=data.visitDate,
        visitTime=data.visitTime,
        purpose=data.purpose,
        status="Pending"
    )

    db.add(visit)
    db.commit()
    db.refresh(visit)

    return {
        "message": "Visit request submitted",
        "status": visit.status
    }


@router.get("/visits")
def get_visits(db: Session = Depends(get_db)):

    visits = db.query(Visitor).all()

    return [
        {
            "visitorId": v.visitorId,
            "name": v.name,
            "resident": v.resident,
            "visitDate": v.visitDate,
            "visitTime": v.visitTime,
            "purpose": v.purpose,
            "status": v.status
        }
        for v in visits
    ]

@router.get("/appointments/{resident_id}")
def get_appointments(
    resident_id: int,
    db: Session = Depends(get_db)
):

    appointments = db.query(Appointment).filter(
        Appointment.resident_id == resident_id
    ).all()

    return [
        {
            "title": a.title,
            "date": str(a.appointmentDate),
            "time": a.appointmentTime,
            "status": a.status
        }
        for a in appointments
    ]
