# app/models/doctor.py
from sqlalchemy import Column, String, ForeignKey, Integer
from sqlalchemy.orm import relationship
import uuid
from app.database import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), unique=True)
    specialisation = Column(String, nullable=False)
    experience_years = Column(Integer, default=0)
    bio = Column(String, nullable=True)

    user = relationship("User", back_populates="doctor_profile")
    availability = relationship("Availability", back_populates="doctor")
    appointments = relationship("Appointment", back_populates="doctor")