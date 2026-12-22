# users.py
# Creamos el router para todos los usuarios. 

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas
from .. import models
from ..database import SessionLocal

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Dependencia
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = (Depends(get_db))):
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Ese correo ya está registrado")

    new_user = models.User(
        name = user.name,
        email = user.email,
        password_hash=user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/", response_model=List[schemas.UserResponse])
def get_users(db:Session = Depends(get_db)):
    return db.query(models.User).all()