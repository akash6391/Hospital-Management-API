from pydantic import BaseModel,Field
from typing import Annotated,Optional

class PatientCreate(BaseModel):
    name : Annotated[str,Field(...,description = "Name of the patient")]
    city : Annotated[str,Field(...,description = "City of the patient")]
    age : Annotated[int, Field(...,gt = 0,description = "Age of the patient in years")]
    disease : Annotated[str,Field(...,description = "Disease of the patient")]
    height : Annotated[float,Field(...,gt = 0,description = "Height of the patient in mts")]
    weight : Annotated[float,Field(...,gt = 0,description = "Weight of the patient in kgs")] 

class PatientResponse(PatientCreate):
    id : int = Field(...,description = "ID of the patient")
    class Config:
        from_attributes = True

class PatientUpdate(BaseModel):
    name: Optional[Annotated[str, Field(min_length=1, description="Name of the patient")]] = None

    city: Optional[Annotated[str, Field(min_length=1, description="City of the patient")]] = None

    age: Optional[Annotated[int, Field(gt=0, description="Age of the patient")]] = None

    disease: Optional[Annotated[str, Field(min_length=1, description="Disease of the patient")]] = None

    height: Optional[Annotated[float, Field(gt=0, description="Height in cm")]] = None

    weight: Optional[Annotated[float, Field(gt=0, description="Weight in kg")]] = None


class PatientPartialUpdate(BaseModel):
    name: Optional[Annotated[str, Field(min_length=1, description="Name of the patient")]] = None

    city: Optional[Annotated[str, Field(min_length=1, description="City of the patient")]] = None

    age: Optional[Annotated[int, Field(gt=0, description="Age of the patient")]] = None

    disease: Optional[Annotated[str, Field(min_length=1, description="Disease of the patient")]] = None

    height: Optional[Annotated[float, Field(gt=0, description="Height in cm")]] = None

    weight: Optional[Annotated[float, Field(gt=0, description="Weight in kg")]] = None    