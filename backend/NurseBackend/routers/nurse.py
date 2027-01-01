from datetime import date
from typing import List

from fastapi import APIRouter, Body, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import nurse_models as m
import nurse_schemas as s

# NOTE: these routes have no login check yet. Add one here
# (dependencies=[...]) once the team's authentication is ready.
router = APIRouter(prefix="/api/nurse", tags=["Nurse"])


def find(db: Session, model, item_id: int):
    item = db.get(model, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Record not found")
    return item


def save(db: Session, item):
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def add_crud(path, model, schema_in, schema_out, status_type):
    """Adds list, create, update, status change and delete routes for one page."""

    @router.get(path, response_model=List[schema_out])
    def list_items(db: Session = Depends(get_db)):
        return db.query(model).order_by(model.id.desc()).all()

    @router.post(path, response_model=schema_out, status_code=201)
    def create_item(payload: schema_in, db: Session = Depends(get_db)):
        item = model(**payload.model_dump())
        if model is m.EmergencyAlertModel:
            db.add(item)
            db.flush()  # gives the new row its id
            item.alertId = f"EMG-{item.id:03d}"
        return save(db, item)

    @router.put(path + "/{item_id}", response_model=schema_out)
    def update_item(item_id: int, payload: schema_in, db: Session = Depends(get_db)):
        item = find(db, model, item_id)
        # only fields that were sent, so omitted ones (e.g. resolution) are kept
        for key, value in payload.model_dump(exclude_unset=True).items():
            setattr(item, key, value)
        return save(db, item)

    @router.patch(path + "/{item_id}/status", response_model=schema_out)
    def update_status(item_id: int, status: status_type = Body(..., embed=True), db: Session = Depends(get_db)):
        item = find(db, model, item_id)
        item.status = status
        return save(db, item)

    @router.delete(path + "/{item_id}", status_code=204)
    def delete_item(item_id: int, db: Session = Depends(get_db)):
        db.delete(find(db, model, item_id))
        db.commit()


add_crud("/appointments", m.AppointmentModel, s.AppointmentIn, s.AppointmentOut, s.AppointmentStatus)
add_crud("/care-tasks", m.CareTaskModel, s.CareTaskIn, s.CareTaskOut, s.TaskStatus)
add_crud("/observations", m.ObservationModel, s.ObservationIn, s.ObservationOut, s.ObservationStatus)
add_crud("/medical-records", m.MedicalRecordModel, s.MedicalRecordIn, s.MedicalRecordOut, s.RecordStatus)
add_crud("/medicines", m.MedicineModel, s.MedicineIn, s.MedicineOut, s.DoseStatus)
add_crud("/emergency-alerts", m.EmergencyAlertModel, s.EmergencyIn, s.EmergencyOut, s.AlertStatus)


@router.get("/residents", response_model=List[s.ResidentOut])
def get_residents(db: Session = Depends(get_db)):
    return db.query(m.ResidentModel).order_by(m.ResidentModel.id).all()


@router.get("/overview", response_model=s.OverviewOut)
def get_overview(db: Session = Depends(get_db)):
    today = date.today().isoformat()
    tasks = db.query(m.CareTaskModel).filter(m.CareTaskModel.date == today)
    return {
        "assignedResidents": db.query(m.ResidentModel).filter(m.ResidentModel.status == "Active").count(),
        "completedTasks": tasks.filter(m.CareTaskModel.status == "Completed").count(),
        "totalTasks": tasks.count(),
        "medicineDoses": db.query(m.MedicineModel)
        .filter(m.MedicineModel.startDate <= today, m.MedicineModel.endDate >= today).count(),
        "observationsToday": db.query(m.ObservationModel).filter(m.ObservationModel.date == today).count(),
    }


@router.get("/profile", response_model=s.ProfileIn)
def get_profile(db: Session = Depends(get_db)):
    profile = db.query(m.NurseProfileModel).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not created yet")
    return profile


@router.put("/profile", response_model=s.ProfileIn)
def update_profile(payload: s.ProfileIn, db: Session = Depends(get_db)):
    profile = db.query(m.NurseProfileModel).first() or m.NurseProfileModel()
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)
    return save(db, profile)
