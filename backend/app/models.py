# models.py
# models son los planos 

from datetime import datetime, timezone
from sqlalchemy import Integer, Column, String, Boolean, DateTime, Text, ForeignKey
from .database import Base

class User(Base):
    # Creamos la tabla usuario.
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class Employee(Base):
    # Creamos la tabla empleados.
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    department = Column(String, nullable=False)
    active = Column(Boolean, default=True)

class Equipment(Base):
    # Creamos la tabla de equipos. 
    __tablename__ = "equipment"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    serial_number = Column(String, unique=True, index=True, nullable=False)
    status = Column(String, default="Disponible", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class Loan(Base):
    # Creamos la tabla Loan.
    __tablename__ = "loans"

    id = Column(Integer,primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipment.id"), nullable=False)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False) 
    loan_date = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    expected_return_date = Column(DateTime, nullable=False)
    actual_return_date = Column(DateTime, nullable=True)
    status = Column(String, default="Activo", nullable=False)
    return_notes = Column(Text, nullable=True)
