# loans.py
# Este es el motor de la lógica de negocio. 

from datetime import datetime, timezone
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, models
from ..database import SessionLocal

router = APIRouter(
    prefix="/loans",
    tags=["Loans"]
)

# Dependencia.
def get_db():
    db = SessionLocal()
    try: 
        yield db 
    finally:
        db.close()


@router.post("/", response_model=schemas.LoanResponse)
def create_loan(loan:schemas.LoanCreate, db: Session = (Depends(get_db))):
    equipment = db.query(models.Equipment).filter(
        models.Equipment.id == loan.equipment_id 
    ).first()

    if not equipment:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    if equipment.status != "Disponible": # type: ignore
        raise HTTPException(status_code=400, detail="El equipo no está disponible")

    # Si está disponible creamos el préstamo.
    new_loan = models.Loan(**loan.model_dump())
    equipment.status = "Prestado" # type: ignore
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)
    return new_loan


@router.put("/{loan_id}/return", response_model=schemas.LoanResponse)
def return_device(loan_id: int, return_data: schemas.LoanReturn, db: Session = Depends(get_db)):
    loan = db.query(models.Loan).filter(
        models.Loan.id == loan_id
    ).first()

    if not loan:
        raise HTTPException(status_code=404, detail= "Préstamo no encontrado")

    if loan.status != "Activo": #type: ignore
        raise HTTPException(status_code=400, detail="Este préstamo ya fue cerrado")

    loan.status = "Devuelto" # type:ignore
    loan.actual_return_date = datetime.now(timezone.utc) # type: ignore
    loan.return_notes = return_data.return_notes # type: ignore

    equipment =  db.query(models.Equipment).filter(
        models.Equipment.id == loan.equipment_id
    ).first()

    if equipment:
        equipment.status = "Disponible" # type: ignore

    db.commit()
    db.refresh(loan)
    return loan

@router.get("/", response_model=List[schemas.LoanResponse])
def get_loans(db: Session = Depends(get_db)):
    return db.query(models.Loan).all()
