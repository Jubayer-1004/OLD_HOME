
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Admission, Room, ResidentExtra

router = APIRouter(
    prefix="/api/family/resident",
    tags=["Resident Overview"]
)


@router.get("/{resident_id}")
def get_resident(resident_id: int, db: Session = Depends(get_db)):

    resident = db.query(Admission).filter(
        Admission.id == resident_id
    ).first()

    if not resident:
        raise HTTPException(
            status_code=404,
            detail="Resident not found"
        )

    room = db.query(Room).filter(
        Room.roomNumber == resident.allocatedRoom
    ).first()

    extra = db.query(ResidentExtra).filter(
        ResidentExtra.resident_id == resident_id
    ).first()

    return {
        "name": resident.fullName,
        "age": resident.age,
        "picture": extra.picture if extra else None,
        "roomNumber": resident.allocatedRoom,
        "healthStatus": (
            extra.healthStatus if extra else "Monitoring"
        ),
        "roomType": room.roomType if room else None
    }
