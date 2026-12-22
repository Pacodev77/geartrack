# GearTrack — Sistema de Control y Préstamo de Equipos

Aplicación web full-stack para gestionar el inventario de equipos, el directorio de empleados y el registro de préstamos y devoluciones en tiempo real.

## Características principales
- **Gestión de equipos:** Registro de nuevos equipos y visualización de su estado (`Disponible` / `Prestado`).
- **Directorio de empleados:** Alta de empleados y filtrado automático de empleados activos.
- **Control de préstamos:** Registro de préstamos vinculando equipo disponible y empleado activo.
- **Devoluciones en un clic:** Al devolver un equipo, el préstamo se marca como cerrado y el equipo regresa automáticamente a estado `Disponible`.

## Tecnologías utilizadas
- **Backend:** Python, FastAPI, SQLite, Pydantic v2
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla, `fetch` API, async/await)
- **Control de versiones:** Git y GitHub

## Estructura del proyecto
```text
geartrack/
├── backend/       # API REST con FastAPI, modelos, esquemas y rutas
├── frontend/      # Interfaz web (index.html, styles.css, app.js)
├── .gitignore
└── README.md

# Cómo correrlo localmente
- Clona este repositorio: 
git clone https://github.com/Pacodev77/geartrack.git
cd geartrack

--Crea y activa un entorno virtual (Backend):
python3 -m venv venv
source venv/bin/activate

(En Windows usa venv\Scripts\activate)

-- Instala las dependencias:
pip install fastapi uvicorn sqlalchemy pydantic

- Inicia el servidor de la API
uvicorn backend.main:app --reload

- Abre el Frontend:
Abre el archivo frontend/index.html en tu navegador (o usa la extensión Live Server en VS Code).

* Desarrollado por Paco — GitHub
* Icono (favicon) creado por Magnific.