# app/models/appointment.py
from sqlalchemy import Column, String, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
import enum, uuid
from app.database import Base

class AppointmentStatus(str, enum.Enum):
    booked = "booked"
    completed = "completed"
    cancelled = "cancelled"

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    doctor_id = Column(String, ForeignKey("doctors.id"))
    patient_id = Column(String, ForeignKey("patients.id"))
    slot_time = Column(DateTime, nullable=False)
    status = Column(Enum(AppointmentStatus), default="booked")
    note = Column(Text, nullable=True)  # doctor fills this on completion

    doctor = relationship("Doctor", back_populates="appointments")
    patient = relationship("Patient", back_populates="appointments")