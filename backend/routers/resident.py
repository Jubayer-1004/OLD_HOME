from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from resident_models import (
    ResidentModel,
    ResidentContactModel,
    ResidentMealModel,
    ResidentReminderModel,
    ResidentEmergencyRequestModel
)
from resident_schemas import (
    ResidentCreate,
    ResidentUpdate,
    ResidentOut,
    ResidentContactCreate,
    ResidentContactOut,
    ResidentMealCreate,
    ResidentMealOut,
    ResidentReminderCreate,
    ResidentReminderOut,
    ResidentEmergencyRequestCreate,
    ResidentEmergencyRequestOut
)

router = APIRouter(prefix="/residents", tags=["Residents"])


# RESIDENT ENDPOINTS

@router.post("/", response_model=ResidentOut)
def create_resident(data: ResidentCreate, db: Session = Depends(get_db)):
    resident = ResidentModel(**data.dict())
    db.add(resident)
    db.commit()
    db.refresh(resident)
    return resident


@router.get("/", response_model=list[ResidentOut])
def get_residents(db: Session = Depends(get_db)):
    return db.query(ResidentModel).all()


@router.get("/{resident_id}", response_model=ResidentOut)
def get_resident(resident_id: int, db: Session = Depends(get_db)):
    resident = db.query(ResidentModel).filter(
        ResidentModel.resident_id == resident_id
    ).first()

    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")

    return resident


@router.put("/{resident_id}", response_model=ResidentOut)
def update_resident(
    resident_id: int,
    data: ResidentUpdate,
    db: Session = Depends(get_db)
):
    resident = db.query(ResidentModel).filter(
        ResidentModel.resident_id == resident_id
    ).first()

    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(resident, key, value)

    db.commit()
    db.refresh(resident)
    return resident


@router.delete("/{resident_id}")
def delete_resident(resident_id: int, db: Session = Depends(get_db)):
    resident = db.query(ResidentModel).filter(
        ResidentModel.resident_id == resident_id
    ).first()

    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")

    db.delete(resident)
    db.commit()
    return {"message": "Resident deleted successfully"}


# CONTACT ENDPOINTS

@router.post("/contacts/", response_model=ResidentContactOut)
def create_contact(data: ResidentContactCreate, db: Session = Depends(get_db)):
    if not db.query(ResidentModel).filter(
        ResidentModel.resident_id == data.resident_id
    ).first():
        raise HTTPException(status_code=404, detail="Resident not found")

    contact = ResidentContactModel(**data.dict())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


@router.get("/{resident_id}/contacts", response_model=list[ResidentContactOut])
def get_contacts(resident_id: int, db: Session = Depends(get_db)):
    return db.query(ResidentContactModel).filter(
        ResidentContactModel.resident_id == resident_id
    ).all()


# MEAL ENDPOINTS

@router.post("/meals/", response_model=ResidentMealOut)
def create_meal(data: ResidentMealCreate, db: Session = Depends(get_db)):
    if not db.query(ResidentModel).filter(
        ResidentModel.resident_id == data.resident_id
    ).first():
        raise HTTPException(status_code=404, detail="Resident not found")

    meal = ResidentMealModel(**data.dict())
    db.add(meal)
    db.commit()
    db.refresh(meal)
    return meal


@router.get("/{resident_id}/meals", response_model=list[ResidentMealOut])
def get_meals(resident_id: int, db: Session = Depends(get_db)):
    return db.query(ResidentMealModel).filter(
        ResidentMealModel.resident_id == resident_id
    ).all()


# REMINDER ENDPOINTS

@router.post("/reminders/", response_model=ResidentReminderOut)
def create_reminder(data: ResidentReminderCreate, db: Session = Depends(get_db)):
    if not db.query(ResidentModel).filter(
        ResidentModel.resident_id == data.resident_id
    ).first():
        raise HTTPException(status_code=404, detail="Resident not found")

    reminder = ResidentReminderModel(**data.dict())
    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    return reminder


@router.get("/{resident_id}/reminders", response_model=list[ResidentReminderOut])
def get_reminders(resident_id: int, db: Session = Depends(get_db)):
    return db.query(ResidentReminderModel).filter(
        ResidentReminderModel.resident_id == resident_id
    ).all()


# EMERGENCY REQUEST ENDPOINTS

@router.post("/emergency/", response_model=ResidentEmergencyRequestOut)
def create_emergency_request(
    data: ResidentEmergencyRequestCreate,
    db: Session = Depends(get_db)
):
    if not db.query(ResidentModel).filter(
        ResidentModel.resident_id == data.resident_id
    ).first():
        raise HTTPException(status_code=404, detail="Resident not found")

    request = ResidentEmergencyRequestModel(**data.dict())
    db.add(request)
    db.commit()
    db.refresh(request)
    return request


@router.get("/{resident_id}/emergency", response_model=list[ResidentEmergencyRequestOut])
def get_emergency_requests(resident_id: int, db: Session = Depends(get_db)):
    return db.query(ResidentEmergencyRequestModel).filter(
        ResidentEmergencyRequestModel.resident_id == resident_id
    ).all()
    