import app
from fastapi import FastAPI
from app.database import engine, Base
from app.models import patient,doctor 
from app.routes import patient
from app.routes import auth
from app.routes import doctor
from app.routes import appointment

# create the database tablesS
app = FastAPI()
Base.metadata.create_all(bind=engine)

# include patient router
app.include_router(patient.router)

# include doctor router
app.include_router(doctor.router)

# include appointment router
app.include_router(appointment.router)

# include auth router
app.include_router(auth.router)

@app.get("/")
def home():
    return {"message": "Hospital API is running"}