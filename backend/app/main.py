from fastapi import FastAPI

app = FastAPI(
    title="SCAMQUEST-AI",
    description="AI-powered Financial Scam Intelligence and Investor Protection Platform",
    version="1.0.0"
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
        "status": "healthy"
    }
