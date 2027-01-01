from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints, model_validator


def text(limit, required=False):
    return Annotated[str, StringConstraints(strip_whitespace=True, max_length=limit, min_length=1 if required else 0)]


Name = text(150, True)
Room = text(50, True)
Day = Annotated[str, StringConstraints(pattern=r"^\d{4}-\d{2}-\d{2}$")]
Clock = Annotated[str, StringConstraints(pattern=r"^\d{2}:\d{2}$")]
Notes = text(5000)
Vital = text(10)
Priority = Literal["Critical", "High", "Medium", "Low"]
AppointmentStatus = Literal["Scheduled", "Completed", "Cancelled", "Pending"]
TaskStatus = Literal["Pending", "Completed", "Overdue"]
ObservationStatus = Literal["Normal", "Abnormal", "Pending Review"]
RecordStatus = Literal["Ongoing", "Completed", "Under Review"]
DoseStatus = Literal["Pending", "Given", "Missed"]
AlertStatus = Literal["Pending", "Responding", "Resolved"]


class Base(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ResidentOut(Base):
    id: int
    name: str
    age: int
    gender: str
    room: str
    phone: str
    admissionDate: str
    status: str
    bloodGroup: str
    condition: str
    address: str


class Record(Base):
    resident: Name
    room: Room


class AppointmentIn(Record):
    doctor: Name
    department: text(100) = "General Medicine"
    date: Day
    time: Clock
    type: text(100) = "Regular Checkup"
    location: text(150) = ""
    notes: Notes = ""
    status: AppointmentStatus = "Scheduled"


class CareTaskIn(Record):
    task: text(255, True)
    category: text(100) = "Personal Care"
    date: Day
    time: Clock
    assignedTo: Name
    priority: Literal["Low", "Medium", "High"] = "Medium"
    status: TaskStatus = "Pending"
    notes: Notes = ""


class ObservationIn(Record):
    date: Day
    time: Clock
    systolic: Vital = ""
    diastolic: Vital = ""
    temperature: Vital = ""
    pulse: Vital = ""
    oxygen: Vital = ""
    bloodSugar: Vital = ""
    weight: Vital = ""
    notes: Notes = ""
    status: ObservationStatus = "Pending Review"
    recordedBy: Name


class MedicalRecordIn(Record):
    date: Day
    type: text(100) = "General Checkup"
    diagnosis: text(255, True)
    doctor: Name
    treatment: text(5000, True)
    notes: Notes = ""
    status: RecordStatus = "Ongoing"


class MedicineIn(Record):
    """Dose status is not accepted here. Change it with PATCH /medicines/{id}/status."""
    medicine: Name
    dosage: text(100, True)
    frequency: text(50) = "Once Daily"
    time: Clock
    startDate: Day
    endDate: Day
    instruction: text(100) = "After Food"
    prescribedBy: Name
    notes: Notes = ""

    @model_validator(mode="after")
    def check_dates(self):
        if self.endDate < self.startDate:
            raise ValueError("End date cannot be earlier than start date.")
        return self


class EmergencyIn(Record):
    emergencyType: text(100, True)
    priority: Priority = "Medium"
    date: Day
    time: Clock
    description: text(5000, True)
    assignedStaff: text(150) = ""
    contactNumber: text(30) = ""
    location: text(150) = ""
    status: AlertStatus = "Pending"
    resolution: Notes = ""


class AppointmentOut(AppointmentIn):
    id: int


class CareTaskOut(CareTaskIn):
    id: int


class ObservationOut(ObservationIn):
    id: int


class MedicalRecordOut(MedicalRecordIn):
    id: int


class MedicineOut(MedicineIn):
    id: int
    status: DoseStatus


class EmergencyOut(EmergencyIn):
    id: int
    alertId: str


class ProfileIn(Base):
    name: Name
    email: Annotated[str, StringConstraints(strip_whitespace=True, max_length=150, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")]
    phone: text(30, True)
    employeeId: text(50) = ""
    designation: text(100) = ""
    department: text(100) = ""
    joiningDate: text(20) = ""
    address: text(255) = ""


class OverviewOut(BaseModel):
    assignedResidents: int
    completedTasks: int
    totalTasks: int
    medicineDoses: int
    observationsToday: int
