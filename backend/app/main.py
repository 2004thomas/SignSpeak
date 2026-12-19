from app.api.signs import router as signs_router
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database.connection import engine

app = FastAPI(
    title="SignSpeak API",
    description=(
        "Backend API for bidirectional translation "
        "between Malayalam speech and Indian Sign Language."
    ),
    version="0.1.0",
)

app.include_router(signs_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": "Welcome to SignSpeak API",
        "status": "running",
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "SignSpeak API",
    }


@app.get("/api/v1/health/db")
def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
            "service": "SignSpeak API",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "database": "disconnected",
            },
        )