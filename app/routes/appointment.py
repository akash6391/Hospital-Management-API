from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.appointment import Appointment  
from app.schemas.appointment import AppointmentCreate
from app.core.security import get_current_user
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/appointments", tags=["Appointments"], dependencies=[Depends(get_current_user)])
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    new_appointment = Appointment(**appointment.dict())    
    db.add(new_appointment) 
    db.commit()
    db.refresh(new_appointment)
    return new_appointment

@router.get("/")
def get_appointments(db: Session = Depends(get_db)):
    appointments = db.query(Appointment).all()
    return appointments

@router.delete("/{appointment_id}")
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if appointment:
        db.delete(appointment)
        db.commit()
        return {"message": "Appointment deleted successfully"}
    else:
        return {"message": "Appointment not found"}
    
@router.get("/{appointment_id}")
def get_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if appointment:
        return appointment
    else:
        return {"message": "Appointment not found"}

@router.put("/{appointment_id}")
def update_appointment(appointment_id: int, appointment_update: AppointmentCreate, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if appointment:
        appointment.patient_id = appointment_update.patient_id
        appointment.doctor_id = appointment_update.doctor_id
        appointment.appointment_date = appointment_update.appointment_date
        db.commit()
        db.refresh(appointment)
        return appointment
    else:
        return {"message": "Appointment not found"}
        