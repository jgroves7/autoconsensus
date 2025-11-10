from pydantic import BaseModel
from typing import Any

class VehicleBase(BaseModel):
    year: int
    make: str
    model: str
    trim: str | None = None
    body: str | None = None

class Vehicle(VehicleBase):
    id: int
    class Config:
        from_attributes = True

class Review(BaseModel):
    id: int
    vehicle_id: int
    source_url: str | None = None
    title: str | None = None
    body: str | None = None
    rating: float | None = None
    issues: dict | None = None
    sentiments: dict | None = None
    class Config:
        from_attributes = True

