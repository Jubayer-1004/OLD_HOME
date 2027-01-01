from sqlalchemy import Column, Integer, String, Text
from database import Base


class ResidentModel(Base):
    __tablename__ = "residents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    room = Column(String(50), nullable=False)
    phone = Column(String(30), nullable=False, default="")
    admissionDate = Column(String(20), nullable=False, default="")
    status = Column(String(20), nullable=False, default="Active")
    bloodGroup = Column(String(10), nullable=False, default="")
    condition = Column("medicalStatus", String(20), nullable=False, default="Stable")  # CONDITION is reserved in MySQL
    address = Column(String(255), nullable=False, default="")


class NurseRecord:
    """Columns every nurse record has."""
    id = Column(Integer, primary_key=True, autoincrement=True)
    resident = Column(String(150), nullable=False)
    room = Column(String(50), nullable=False)


class AppointmentModel(NurseRecord, Base):
    __tablename__ = "appointments"
    doctor = Column(String(150), nullable=False)
    department = Column(String(100), nullable=False)
    date = Column(String(20), nullable=False)
    time = Column(String(10), nullable=False)
    type = Column(String(100), nullable=False)
    location = Column(String(150), nullable=False, default="")
    notes = Column(Text, nullable=False, default="")
    status = Column(String(30), nullable=False)


class CareTaskModel(NurseRecord, Base):
    __tablename__ = "care_tasks"
    task = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)
    date = Column(String(20), nullable=False)
    time = Column(String(10), nullable=False)
    assignedTo = Column(String(150), nullable=False)
    priority = Column(String(20), nullable=False)
    status = Column(String(30), nullable=False)
    notes = Column(Text, nullable=False, default="")


class ObservationModel(NurseRecord, Base):
    __tablename__ = "health_observations"
    date = Column(String(20), nullable=False)
    time = Column(String(10), nullable=False)
    systolic = Column(String(10), nullable=False, default="")
    diastolic = Column(String(10), nullable=False, default="")
    temperature = Column(String(10), nullable=False, default="")
    pulse = Column(String(10), nullable=False, default="")
    oxygen = Column(String(10), nullable=False, default="")
    bloodSugar = Column(String(10), nullable=False, default="")
    weight = Column(String(10), nullable=False, default="")
    notes = Column(Text, nullable=False, default="")
    status = Column(String(30), nullable=False)
    recordedBy = Column(String(150), nullable=False)


class MedicalRecordModel(NurseRecord, Base):
    __tablename__ = "medical_records"
    date = Column(String(20), nullable=False)
    type = Column(String(100), nullable=False)
    diagnosis = Column(String(255), nullable=False)
    doctor = Column(String(150), nullable=False)
    treatment = Column(Text, nullable=False)
    notes = Column(Text, nullable=False, default="")
    status = Column(String(30), nullable=False)


class MedicineModel(NurseRecord, Base):
    __tablename__ = "medicine_schedules"
    medicine = Column(String(150), nullable=False)
    dosage = Column(String(100), nullable=False)
    frequency = Column(String(50), nullable=False)
    time = Column(String(10), nullable=False)
    startDate = Column(String(20), nullable=False)
    endDate = Column(String(20), nullable=False)
    instruction = Column(String(100), nullable=False, default="")
    prescribedBy = Column(String(150), nullable=False)
    status = Column(String(30), nullable=False, default="Pending")
    notes = Column(Text, nullable=False, default="")


class EmergencyAlertModel(NurseRecord, Base):
    __tablename__ = "emergency_alerts"
    alertId = Column(String(20), nullable=False, default="")
    emergencyType = Column(String(100), nullable=False)
    priority = Column(String(20), nullable=False)
    date = Column(String(20), nullable=False)
    time = Column(String(10), nullable=False)
    description = Column(Text, nullable=False)
    assignedStaff = Column(String(150), nullable=False, default="")
    contactNumber = Column(String(30), nullable=False, default="")
    location = Column(String(150), nullable=False, default="")
    status = Column(String(30), nullable=False)
    resolution = Column(Text, nullable=False, default="")


class NurseProfileModel(Base):
    __tablename__ = "nurse_profiles"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False)
    phone = Column(String(30), nullable=False)
    employeeId = Column(String(50), nullable=False, default="")
    designation = Column(String(100), nullable=False, default="")
    department = Column(String(100), nullable=False, default="")
    joiningDate = Column(String(20), nullable=False, default="")
    address = Column(String(255), nullable=False, default="")
