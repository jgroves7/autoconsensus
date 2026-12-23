from sqlalchemy.orm import Session

from ..db import SessionLocal
from .carcomplaints import CarComplaintsIngestor
from .normalize import persist_review, upsert_vehicle

if __name__ == "__main__":
    db: Session = SessionLocal()
    ing = CarComplaintsIngestor(2012, "Toyota", "Camry")
    v = upsert_vehicle(db, 2012, "Toyota", "Camry")
    for rr in ing.fetch():
        persist_review(db, v, rr)
    print("Done")

