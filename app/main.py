
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.network import router as network_router


# Initialize FastAPI
app = FastAPI(
    title="WiFiSec API",
    description="Authorized Wi-Fi Security Assessment Platform",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(
    network_router,
    prefix="/api/v1",
)


@app.get("/")
def root():
    return {
        "name": "WiFiSec API",
        "status": "running",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy",
        "service": "WiFiSec Backend",
    }
