import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import crud, models, schemas
from .db import engine
from .deps import DBSession

# Ensure metadata exists (use Alembic later; SQL is pre-seeded via init script)
if os.getenv("AUTO_CREATE_TABLES", "1") == "1":
    models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AutoConsensus API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/vehicles", response_model=list[schemas.Vehicle])
def search(db: DBSession, q: str | None = None, year: int | None = None):
    return crud.search_vehicles(db, q=q, year=year)

@app.get("/vehicles/{vehicle_id}", response_model=schemas.Vehicle)
def vehicle_detail(vehicle_id: int, db: DBSession):
    v = crud.get_vehicle(db, vehicle_id)
    if not v:
        return {"detail": "Not found"}
    return v

@app.get("/vehicles/{vehicle_id}/reviews", response_model=list[schemas.Review])
def vehicle_reviews(vehicle_id: int, db: DBSession):
    return crud.get_reviews_for_vehicle(db, vehicle_id)
