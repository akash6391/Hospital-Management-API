from pydantic import BaseModel, Field
from datetime import date

class AppointmentCreate(BaseModel):
    patient_id: int = Field(description="ID of the patient")
    doctor_id: int = Field(description="ID of the doctor")
    appointment_date: date = Field(description="Date of the appointment")

class AppointmentUpdate(BaseModel):
    patient_id: int = Field(description="ID of the patient")
    doctor_id: int = Field(description="ID of the doctor")
    appointment_date: date = Field(description="Date of the appointment")    