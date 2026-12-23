from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models


def get_vehicle(db: Session, vehicle_id: int):
    return db.get(models.Vehicle, vehicle_id)

def search_vehicles(db: Session, q: str | None = None, year: int | None = None):
    stmt = select(models.Vehicle)
    if q:
        q_like = f"%{q.lower()}%"
        stmt = stmt.where(models.Vehicle.make.ilike(q_like) | models.Vehicle.model.ilike(q_like))
    if year:
        stmt = stmt.where(models.Vehicle.year == year)
    return db.execute(stmt.limit(50)).scalars().all()

def get_reviews_for_vehicle(db: Session, vehicle_id: int):
    stmt = select(models.Review).where(models.Review.vehicle_id == vehicle_id).limit(100)
    return db.execute(stmt).scalars().all()

