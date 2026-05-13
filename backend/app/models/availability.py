# app/models/availability.py
from sqlalchemy import Column, String, ForeignKey, Integer, Time
from sqlalchemy.orm import relationship
import uuid
from app.database import Base

class Availability(Base):
    __tablename__ = "availability"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    doctor_id = Column(String, ForeignKey("doctors.id"))
    # 0=Monday, 1=Tuesday ... 6=Sunday
    day_of_week = Column(Integer, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    slot_duration_mins = Column(Integer, default=30)

    doctor = relationship("Doctor", back_populates="availability")