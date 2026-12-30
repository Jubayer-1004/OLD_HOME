
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import HealthUpdate, Admission

router = APIRouter(
    prefix="/api/family/health",
    tags=["Health Updates"]
)


@router.get("/{resident_id}")
def get_health_updates(
    resident_id: int,
    db: Session = Depends(get_db)
):

    resident = db.query(Admission).filter(
        Admission.id == resident_id
    ).first()

    if not resident:
        raise HTTPException(
            status_code=404,
            detail="Resident not found"
        )

    updates = db.query(HealthUpdate).filter(
        HealthUpdate.resident_id == resident_id
    ).all()

    return [
        {
            "bloodPressure": item.bloodPressure,
            "temperature": item.temperature,
            "medicine": item.medicine,
            "medicalReport": item.medicalReport
        }
        for item in updates
    ]
