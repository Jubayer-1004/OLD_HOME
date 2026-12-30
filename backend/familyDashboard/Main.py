
from fastapi import FastAPI

from database import engine, Base

from routers import (
    resident,
    health,
    meals,
    visits,
    dashboard
)

app = FastAPI(
    title="OLD_HOME Family Dashboard",
    description="Family Dashboard Backend API",
    version="1.0"
)

# Create new database tables
Base.metadata.create_all(bind=engine)

# Connect all feature routers
app.include_router(resident.router)
app.include_router(health.router)
app.include_router(meals.router)
app.include_router(visits.router)
app.include_router(dashboard.router)


@app.get("/")
def home():
    return {
        "message": "OLD_HOME Family Dashboard Backend Running"
    }
