# schemas.py
# schemas.py es el validador de datos. ES como una aduana. 

from datetime import datetime
from pydantic import BaseModel
from typing import Optional

# Clase para los empleados.
class EmployeeBase(BaseModel):
    name: str
    email: str
    department: str

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeResponse(EmployeeBase):
    id: int 
    active: bool
    model_config = {"from_attributes": True}

# Clase para los equipos 
class EquipmentBase(BaseModel):
    name: str
    category: str
    serial_number: str

class EquipmentCreate(EquipmentBase):
    pass

class EquipmentResponse(EquipmentBase):
    id: int
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}

# Paso 1 del Sprint 3: Esquemas en backend/app/schemas.py
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str 
    email: str
    created_at: datetime
    model_config = {"from_attributes": True}

# Clase Loan (Préstamo)
class LoanCreate(BaseModel):
    equipment_id: int
    employee_id: int
    user_id: int
    expected_return_date: datetime

class LoanReturn(BaseModel):
    return_notes: Optional[str] = None

class LoanResponse(BaseModel):
    id: int
    equipment_id: int
    employee_id: int
    user_id: int
    loan_date: datetime
    expected_return_date: datetime
    actual_return_date: Optional[datetime] = None
    status: str
    return_notes: Optional[str] = None
    model_config = {"from_attributes": True}
