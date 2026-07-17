from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.db.database import engine

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

@app.get("/")
async def root():
    return {
        "app": settings.app_name,
        "provider": settings.llm_provider,
    }

