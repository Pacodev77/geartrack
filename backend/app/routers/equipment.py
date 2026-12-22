# equipment.py
# Creamos el router, la ruta de la API.

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas
from .. import models
from ..database import SessionLocal

router = APIRouter(
    prefix="/equipment",
    tags=["Equipment"] 
)

# Dependencia
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.EquipmentResponse)
def create_equipment(equipment: schemas.EquipmentCreate, db: Session = (Depends(get_db))):
    existing_equipment = db.query(models.Equipment).filter(
        models.Equipment.serial_number == equipment.serial_number
    ).first()

    if existing_equipment:
        raise HTTPException(status_code=400, detail="Ese número de serie ya está registrado")

    new_equipment = models.Equipment(**equipment.model_dump())
    db.add(new_equipment)
    db.commit()
    db.refresh(new_equipment)
    return new_equipment


@router.get("/", response_model=List[schemas.EquipmentResponse])
def get_equipment(db:Session = Depends(get_db)):
    return db.query(models.Equipment).all()