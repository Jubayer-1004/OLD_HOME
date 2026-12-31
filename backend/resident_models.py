from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    Boolean,
    ForeignKey,
    func
)

from database import Base


class ResidentModel(Base):
    __tablename__ = "residents"

    resident_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(150), nullable=False)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(String(20), nullable=True)
    room_number = Column(String(30), nullable=True)
    phone = Column(String(20), nullable=True)
    email = Column(String(150), nullable=True)
    address = Column(Text, nullable=True)
    admission_date = Column(Date, nullable=True)
    medical_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.current_timestamp())


class ResidentContactModel(Base):
    __tablename__ = "resident_contacts"

    contact_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    resident_id = Column(
        Integer,
        ForeignKey("residents.resident_id", ondelete="CASCADE"),
        nullable=False
    )
    contact_name = Column(String(150), nullable=False)
    relationship = Column(String(50), nullable=True)
    phone = Column(String(20), nullable=False)
    email = Column(String(150), nullable=True)
    is_emergency_contact = Column(Boolean, default=False)


class ResidentMealModel(Base):
    __tablename__ = "resident_meals"

    meal_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    resident_id = Column(
        Integer,
        ForeignKey("residents.resident_id", ondelete="CASCADE"),
        nullable=False
    )
    meal_date = Column(Date, nullable=False)
    meal_type = Column(String(50), nullable=False)
    meal_name = Column(String(150), nullable=False)
    dietary_notes = Column(Text, nullable=True)
    status = Column(String(30), default="Scheduled")
    created_at = Column(DateTime, server_default=func.current_timestamp())


class ResidentReminderModel(Base):
    __tablename__ = "resident_reminders"

    reminder_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    resident_id = Column(
        Integer,
        ForeignKey("residents.resident_id", ondelete="CASCADE"),
        nullable=False
    )
    reminder_type = Column(String(50), nullable=False)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    reminder_datetime = Column(DateTime, nullable=False)
    status = Column(String(30), default="Pending")
    created_at = Column(DateTime, server_default=func.current_timestamp())


class ResidentEmergencyRequestModel(Base):
    __tablename__ = "resident_emergency_requests"

    request_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    resident_id = Column(
        Integer,
        ForeignKey("residents.resident_id", ondelete="CASCADE"),
        nullable=False
    )
    emergency_type = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(30), default="Pending")
    requested_at = Column(DateTime, server_default=func.current_timestamp())