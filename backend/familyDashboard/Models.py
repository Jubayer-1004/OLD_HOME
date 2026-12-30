
from sqlalchemy import Column, Integer, String, Text, Float, Date, ForeignKey, Boolean
from database import Base


# Existing Admissions Table
class Admission(Base):
    __tablename__ = "admissions"

    id = Column(Integer, primary_key=True)
    fullName = Column(String(150))
    age = Column(Integer)
    gender = Column(String(20))
    allocatedRoom = Column(String(50))
    medicalCondition = Column(Text)
    status = Column(String(50))


# Existing Rooms Table
class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True)
    roomNumber = Column(String(50))
    roomType = Column(String(100))
    floor = Column(String(50))


# Existing Visitors Table
class Visitor(Base):
    __tablename__ = "visitors"

    id = Column(Integer, primary_key=True)
    visitorId = Column(String(50))
    name = Column(String(150))
    email = Column(String(150))
    phone = Column(String(30))
    resident = Column(String(150))
    relationship = Column(String(50))
    visitDate = Column(String(20))
    visitTime = Column(String(20))
    purpose = Column(String(255))
    status = Column(String(50))

# 1. Resident Extra Information
class ResidentExtra(Base):
    __tablename__ = "resident_extra"

    id = Column(Integer, primary_key=True)
    resident_id = Column(Integer, ForeignKey("admissions.id"))
    picture = Column(String(255))
    healthStatus = Column(String(50))


# 2. Health Updates
class HealthUpdate(Base):
    __tablename__ = "health_updates"

    id = Column(Integer, primary_key=True)
    resident_id = Column(Integer, ForeignKey("admissions.id"))
    bloodPressure = Column(String(30))
    temperature = Column(Float)
    medicine = Column(String(150))
    medicalReport = Column(String(255))


# 3. Meal Information
class Meal(Base):
    __tablename__ = "meals"

    id = Column(Integer, primary_key=True)
    mealDate = Column(Date)
    mealType = Column(String(50))
    mealName = Column(String(150))
    description = Column(Text)


class MealChoice(Base):
    __tablename__ = "meal_choices"

    id = Column(Integer, primary_key=True)
    resident_id = Column(Integer, ForeignKey("admissions.id"))
    meal_id = Column(Integer, ForeignKey("meals.id"))
    choiceDate = Column(Date)


# 4. Appointments
class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)
    resident_id = Column(Integer, ForeignKey("admissions.id"))
    title = Column(String(150))
    appointmentDate = Column(Date)
    appointmentTime = Column(String(30))
    status = Column(String(50))


# 5. Notifications
class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    resident_id = Column(Integer, ForeignKey("admissions.id"))
    message = Column(Text)
    status = Column(String(30), default="Unread")


# 6. Messages
class Message(Base):
    __tablename__ = "family_messages"

    id = Column(Integer, primary_key=True)
    resident_id = Column(Integer, ForeignKey("admissions.id"))
    sender = Column(String(100))
    message = Column(Text)
