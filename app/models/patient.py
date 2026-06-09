from sqlalchemy import Column, Integer, String, Float
from app.database import Base
from pydantic import BaseModel, Field
from typing import Annotated, Optional

class Patient(Base):
    __tablename__ = 'patients'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    city = Column(String(100))
    disease = Column(String(100))
    height = Column(Float)
    weight = Column(Float)

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(description="Name of the patient")]
    age: Annotated[Optional[int], Field(description="Age of the patient")]
    city: Annotated[Optional[str], Field(description="City of residence")]  
    disease: Annotated[Optional[str], Field(description="Disease of the patient")]
    height: Annotated[Optional[float], Field(description="Height of the patient in cm")]
    weight: Annotated[Optional[float], Field(description="Weight of the patient in kg")]
    
from pydantic import BaseModel, ConfigDict

class PatientPartialUpdate(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "age": 25
            }
        }
    )

    name: Optional[str] = None
    city: Optional[str] = None
    age: Optional[int] = None
    disease: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None    