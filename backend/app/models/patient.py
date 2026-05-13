# app/models/patient.py
from sqlalchemy import Column, String, ForeignKey, Date
from sqlalchemy.orm import relationship
import uuid
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), unique=True)
    date_of_birth = Column(Date, nullable=True)
    phone = Column(String, nullable=True)

    user = relationship("User", back_populates="patient_profile")
    appointments = relationship("Appointment", back_populates="patient")