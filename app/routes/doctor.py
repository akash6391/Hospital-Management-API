from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.appointment import Appointment

from app.models.doctor import Doctor
from app.schemas.doctor import DoctorCreate
from app.core.security import get_current_user
from fastapi.security import OAuth2PasswordBearer  

router = APIRouter(prefix="/doctors",tags=["Doctors"], dependencies=[Depends(get_current_user)])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")  
def create_doctor(doctor:DoctorCreate,db: Session = Depends(get_db)):
    new_doctor = Doctor(**doctor.dict())    

    db.add(new_doctor) 
    db.commit()
    db.refresh(new_doctor)

    return new_doctor

@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if doctor:

        appointments = db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()
        for appointment in appointments:
            db.delete(appointment)
        db.delete(doctor)
        db.commit()
        return {"message": "Doctor deleted successfully"}
    else:
        return {"message": "Doctor not found"}

@router.get("/")
def get_doctors(db: Session = Depends(get_db)):
    doctors = db.query(Doctor).all()
    return doctors

@router.get("/{doctor_id}")
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if doctor:
        return doctor
    else:
        return {"message": "Doctor not found"}
    
@router.get("/{doctor_id}/appointments") 
def get_doctor_appointments(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if doctor:
        appointments = db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()
        return appointments
    else:
        return {"message": "Doctor not found or no appointments found"}
    
@router.put("/{doctor_id}")
def update_doctor(doctor_id: int, doctor_update: DoctorCreate, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if doctor:
        for key, value in doctor_update.dict().items():
            setattr(doctor, key, value)
        db.commit()
        db.refresh(doctor)
        return doctor
    else:
        return {"message": "Doctor not found"}


