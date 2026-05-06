from pydantic import BaseModel, Field, field_validator
from typing import Optional


class AddressBase(BaseModel):
    label: str = Field(..., min_length=3, max_length=100, description="A short name for the address")
    street: str = Field(..., min_length=3, max_length=150)
    city: str = Field(..., min_length=2, max_length=100)
    latitude: float = Field(..., description="Latitude coordinate in decimal degrees")
    longitude: float = Field(..., description="Longitude coordinate in decimal degrees")

    @field_validator("latitude")
    def validate_latitude(cls, value):
        if not -90 <= value <= 90:
            raise ValueError("Latitude must be between -90 and 90 degrees")
        return value

    @field_validator("longitude")
    def validate_longitude(cls, value):
        if not -180 <= value <= 180:
            raise ValueError("Longitude must be between -180 and 180 degrees")
        return value


class AddressCreate(AddressBase):
    pass


class AddressUpdate(BaseModel):
    label: Optional[str] = Field(None, min_length=3, max_length=100)
    street: Optional[str] = Field(None, min_length=3, max_length=150)
    city: Optional[str] = Field(None, min_length=2, max_length=100)
    latitude: Optional[float] = Field(None, description="Latitude coordinate in decimal degrees")
    longitude: Optional[float] = Field(None, description="Longitude coordinate in decimal degrees")

    @field_validator("latitude")
    def validate_latitude(cls, value):
        if value is not None and not -90 <= value <= 90:
            raise ValueError("Latitude must be between -90 and 90 degrees")
        return value

    @field_validator("longitude")
    def validate_longitude(cls, value):
        if value is not None and not -180 <= value <= 180:
            raise ValueError("Longitude must be between -180 and 180 degrees")
        return value


class AddressDB(AddressBase):
    id: int

    class Config:
        orm_mode = True
