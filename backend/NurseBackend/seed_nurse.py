"""Adds demo residents and a nurse profile. Run once: python seed_nurse.py"""
from database import Base, SessionLocal, engine
from nurse_models import NurseProfileModel, ResidentModel

Base.metadata.create_all(bind=engine)

with SessionLocal() as db:
    if not db.query(ResidentModel).first():
        db.add_all([
            ResidentModel(name="Abdul Karim", age=74, gender="Male", room="A-101", phone="01712345678",
                          admissionDate="2026-01-12", bloodGroup="B+", address="Dhaka, Bangladesh"),
            ResidentModel(name="Fatema Begum", age=70, gender="Female", room="A-102",
                          address="Dhaka, Bangladesh"),
        ])
    if not db.query(NurseProfileModel).first():
        db.add(NurseProfileModel(name="Nurse Sarah Ahmed", email="sarah@oldhome.com", phone="01712345678",
                                 employeeId="NUR-001", designation="Registered Nurse",
                                 department="Nursing Care", joiningDate="2025-01-15",
                                 address="Dhaka, Bangladesh"))
    db.commit()
print("Done")
