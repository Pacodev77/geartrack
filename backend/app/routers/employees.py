# employees.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas
from .. import models
from ..database import SessionLocal


router = APIRouter(
    prefix="/employees",
    tags=["Employees"] 
)

# Dependencia.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.EmployeeResponse)
def create_employee(employee: schemas.EmployeeCreate, db: Session = (Depends(get_db))):
    existing_employee = db.query(models.Employee).filter(
        models.Employee.email == employee.email
    ).first()

    if existing_employee:
        raise HTTPException(status_code=400, detail="Ese correo electrónico ya está registrado")

    new_employee = models.Employee(**employee.model_dump())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee


@router.get("/", response_model=List[schemas.EmployeeResponse])
def get_employees(db:Session = Depends(get_db)):
    return db.query(models.Employee).all()