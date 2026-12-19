from fastapi import FastAPI

app = FastAPI(
    title="SignSpeak API",
    description=(
        "Backend API for bidirectional translation "
        "between Malayalam speech and Indian Sign Language."
    ),
    version="0.1.0",
)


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
