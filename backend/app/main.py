from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.routes import router as api_router


app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "AI-powered Financial Scam Intelligence "
        "and Investor Protection Platform"
    ),
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)


app.include_router(
    api_router,
    prefix="/api",
    tags=["Scam Analysis"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to SCAMQUEST-AI",
        "status": "Running",
        "platform": "Financial Scam Intelligence"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }
