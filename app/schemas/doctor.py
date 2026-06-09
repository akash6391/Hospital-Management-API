from pydantic import BaseModel,Field
from typing import Annotated,Optional

class DoctorCreate(BaseModel):
    name : Annotated[str,Field(...,description = "Name of the doctor")]
    specialization : Annotated[str,Field(...,description = "Specialization of the doctor")]
    experience : Annotated[int, Field(...,gt = 0,description = "Experience of the doctor in years")]
    city : Annotated[str,Field(...,description = "City of the doctor")]
    fees : Annotated[int,Field(...,gt = 0,description = "Fees of the doctor in INR")]
    rating : Annotated[float,Field(...,gt = 0,lt = 5,description = "Rating of the doctor out of 5")]
    
class DoctorUpdate(BaseModel):    
    name : Optional[Annotated[str,Field(description = "Name of the doctor")]] = None
    specialization : Optional[Annotated[str,Field(description = "Specialization of the doctor")]] = None
    experience : Optional[Annotated[int, Field(gt = 0,description = "Experience of the doctor in years")]] = None
    city : Optional[Annotated[str,Field(description = "City of the doctor")]] = None
    fees : Optional[Annotated[int,Field(gt = 0,description = "Fees of the doctor in INR")]] = None
    rating : Optional[Annotated[float,Field(gt = 0,lt = 5,description = "Rating of the doctor out of 5")]] = None