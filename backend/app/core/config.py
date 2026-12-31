import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv(
        "APP_NAME",
        "SCAMQUEST-AI"
    )

    APP_ENV: str = os.getenv(
        "APP_ENV",
        "development"
    )

    API_HOST: str = os.getenv(
        "API_HOST",
        "0.0.0.0"
    )

    API_PORT: int = int(
        os.getenv("API_PORT", "8000")
    )

    CORS_ORIGINS: list = [
        origin.strip()
        for origin in os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173"
        ).split(",")
        if origin.strip()
    ]


settings = Settings()
