# database.py
# Configuración y conexión de la base de datos.
# Esto es la tubería. 

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./geartrack.db"

# Motor engine
engine = create_engine (SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# Fábrica de Sesiones
SessionLocal = sessionmaker(autocommit= False, autoflush=False, bind=engine)

Base = declarative_base()