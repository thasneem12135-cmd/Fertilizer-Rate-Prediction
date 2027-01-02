
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# User registration
class UserCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# User login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Profile update
class ProfileUpdate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr


# Password change
class PasswordChange(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8, max_length=128)
    confirm_password: str = Field(min_length=8, max_length=128)


# User information response
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)


# Token response after login
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Fertilizer prediction request
class FertilizerPredictionRequest(BaseModel):
    crop_stage: str
    crop_type: str

    nitrogen: float = Field(ge=0)
    phosphorus: float = Field(ge=0)
    potassium: float = Field(ge=0)

    pest_pressure: float = Field(ge=0, le=100)
    weed_pressure: float = Field(ge=0, le=100)
    crop_health: float = Field(ge=0, le=100)

    target_yield: float = Field(ge=0)
    micronutrient_adequacy: float = Field(ge=0, le=100)
    soil_moisture: float = Field(ge=0, le=100)
    historical_yield: float = Field(ge=0)
    field_compaction: float = Field(ge=0, le=100)


# Fertilizer prediction response
class FertilizerPredictionResponse(BaseModel):
    prediction_id: int
    predicted_fertilizer_rate_kg_ha: float
    message: str
