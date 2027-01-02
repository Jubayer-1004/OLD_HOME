from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


# RESIDENT SCHEMAS

class ResidentCreate(BaseModel):
    full_name: str
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    room_number: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    admission_date: Optional[date] = None
    medical_notes: Optional[str] = None


class ResidentUpdate(BaseModel):
    full_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    room_number: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    admission_date: Optional[date] = None
    medical_notes: Optional[str] = None


class ResidentOut(ResidentCreate):
    resident_id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# EMERGENCY CONTACT SCHEMAS

class ResidentContactCreate(BaseModel):
    resident_id: int
    contact_name: str
    relationship: Optional[str] = None
    phone: str
    email: Optional[str] = None
    is_emergency_contact: bool = False


class ResidentContactOut(ResidentContactCreate):
    contact_id: int

    class Config:
        from_attributes = True


# MEAL SCHEMAS

class ResidentMealCreate(BaseModel):
    resident_id: int
    meal_date: date
    meal_type: str
    meal_name: str
    dietary_notes: Optional[str] = None
    status: Optional[str] = "Scheduled"


class ResidentMealOut(ResidentMealCreate):
    meal_id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# REMINDER SCHEMAS

class ResidentReminderCreate(BaseModel):
    resident_id: int
    reminder_type: str
    title: str
    description: Optional[str] = None
    reminder_datetime: datetime
    status: Optional[str] = "Pending"


class ResidentReminderOut(ResidentReminderCreate):
    reminder_id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# EMERGENCY REQUEST SCHEMAS

class ResidentEmergencyRequestCreate(BaseModel):
    resident_id: int
    emergency_type: str
    description: Optional[str] = None
    status: Optional[str] = "Pending"


class ResidentEmergencyRequestOut(ResidentEmergencyRequestCreate):
    request_id: int
    requested_at: Optional[datetime] = None

    class Config:
        from_attributes = True