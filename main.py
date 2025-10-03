from fastapi import FastAPI

from app.api.v1.views.time_entry import time_entries_router
from app.infrastructure.database import Base, engine, init_db

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Test Task SSI", version="1.0.0")


@app.on_event("startup")
async def startup_event():
    init_db()


# Include routers
app.include_router(time_entries_router, prefix="/api/v1")


