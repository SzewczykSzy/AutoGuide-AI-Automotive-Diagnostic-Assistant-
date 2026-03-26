from unittest.mock import Base
from datetime import datetime
from matplotlib.pyplot import cla
from pydantic import BaseModel, Field, field_validator
from enum import Enum


class VehicleIdentity(BaseModel):
    vin: str | None = Field(None, 
                            description="Vehicle Identification Number",
                            pattern=r"^[A-HJ-NPR-Z0-9]{17}$",
                            examples=["1HGCM82633A004352"])
    brand: str = Field(..., description="Vehicle brand", examples=["Toyota", "Ford", "Honda"])
    model: str = Field(..., description="Vehicle model", examples=["Camry", "F-150", "Civic"])
    year: int = Field(..., description="Manufacturing year of the vehicle", ge=1900, examples=[2020])

    @field_validator('year')
    @classmethod
    def validate_year(cls, year: int) -> int:
        current_year = datetime.now().year
        if year > current_year:
            raise ValueError(f"Year cannot be in the future. Current year is {current_year}.")
        return year


class ExpertiseLevel(str, Enum):
    BEGINNER = 'beginner'
    INTERMEDIATE = 'intermediate'
    EXPERT = 'expert'
    

class DiagnosticRequest(BaseModel):
    vehicle: VehicleIdentity = Field(..., description="Vehicle identity information")
    symptoms: str = Field(..., description="Description of the symptoms or issues with the vehicle")
    mileage: int = Field(..., description="Current mileage of the vehicle", ge=0)
    experience_level: ExpertiseLevel = Field(..., description="Level of expertise of the person requesting the diagnostic")


class ModelMetadata(BaseModel):
    model_name: str = Field(..., description="Name of the model used for diagnostics")
    latency: float = Field(..., gt=0, description="Latency in seconds")
    mlflow_run_id: str = Field(..., description="ID of the MLflow experiment run")


class DiagnosticResponse(BaseModel):
    analysis: str = Field(..., description="Analysis of the vehicle's issues based on the provided symptoms")
    safety_alerts: list[str] | None = Field(None, description="List of any safety alerts or warnings related to the vehicle's condition")
    required_tools: list[str] = Field(..., description="List of tools required for the diagnostic or repair process")
    metadata: ModelMetadata = Field(..., description="Metadata about the model used for diagnostics")