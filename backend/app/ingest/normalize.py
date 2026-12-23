from sqlalchemy.orm import Session

from .. import models
from .base import RawReview


def upsert_vehicle(db: Session, year: int, make: str, model: str):
    v = db.query(models.Vehicle).filter_by(year=year, make=make, model=model).first()
    if v:
        return v
    v = models.Vehicle(year=year, make=make, model=model)
    db.add(v)
    db.commit(); db.refresh(v)
    return v


def persist_review(db: Session, v: models.Vehicle, rr: RawReview):
    db.add(models.Review(vehicle_id=v.id, title=rr.title, body=rr.body, source_url=rr.url))
    db.commit()

