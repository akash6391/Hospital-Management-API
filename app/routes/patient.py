from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from app.models.appointment import Appointment
from app.core.security import get_current_user
from app.database import SessionLocal
from app.models.patient import Patient, PatientPartialUpdate, PatientUpdate
from app.schemas.patient import PatientCreate, PatientResponse

router = APIRouter(prefix="/patients", tags=["Patients"], dependencies=[Depends(get_current_user)])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
'''
@router.post("/patients")
def create_patient(patient: patient.PatientCreate, db: Session = Depends(get_db)):
    new_patient = patient.Patient(**patient.dict())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient

'''
@router.get("/patients")
def get_patients(db: Session = Depends(get_db)):
    patients = db.query(Patient).all()
    return patients
# Updated endpoint to return the created patient with a response model

@router.post("/", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    new_patient = Patient(**patient.dict())

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient 


@router.get("/", response_model=list[PatientResponse])
def get_patients(db: Session = Depends(get_db)):
    patients = db.query(Patient).all()
    return patients

@router.delete("/{patient_id}")
def patient_delete(patient_id : int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail = "Patient not found")
    
    appointments = db.query(Appointment).filter(Appointment.patient_id == patient_id).all()
    for appointment in appointments:
        db.delete(appointment)
    
    db.delete(patient)
    db.commit() 
    return {"detail": "Patient deleted successfully"}


# Additional endpoint to get a patient by ID
@router.get("/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail = "Patient not found")
    return patient
"""
@router.put("/{patient_id}", response_model=PatientResponse)
def update_patient(patient_id: int, patient_update: PatientCreate, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail = "Patient not found")
    
    patient.name = patient_update.name
    patient.city = patient_update.city
    patient.age = patient_update.age
    patient.disease = patient_update.disease
    patient.height = patient_update.height
    patient.weight = patient_update.weight

    db.commit()
    db.refresh(patient)

    return patient
"""
# Updated endpoint to allow partial updates using PatientUpdate schema
@router.put("/{patient_id}", response_model=PatientResponse)
def update_patient(patient_id: int, patient_update: PatientUpdate, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail = "Patient not found")
    
    if patient_update.name is not None:
        patient.name = patient_update.name
    if patient_update.city is not None:
        patient.city = patient_update.city
    if patient_update.age is not None:
        patient.age = patient_update.age
    if patient_update.disease is not None:
        patient.disease = patient_update.disease
    if patient_update.height is not None:
        patient.height = patient_update.height
    if patient_update.weight is not None:
        patient.weight = patient_update.weight

    db.commit()
    db.refresh(patient)

    return patient

@router.patch("/{patient_id}", response_model=PatientResponse)
def partial_update_patient(
    patient_id: int,
    patient_update: PatientPartialUpdate,
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    update_data = patient_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(patient, key, value)

    db.commit()
    db.refresh(patient)

    return patient