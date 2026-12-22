# Aquí levantamos el servidor ya creado. 
# main.py

from fastapi import FastAPI
from . import models
from .database import engine
from .routers import equipment, employees, users, loans
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="GearTrack API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://pacodev77.github.io"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(equipment.router)
app.include_router(employees.router)
app.include_router(users.router)
app.include_router(loans.router)
@app.get("/")
def status():
    return {
        "status": "ok",
        "message": "GearTrack API Funcionando"
    }
