import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import health, jobs, upload, download
from app.core.config import settings
from app.db.database import engine, Base
from app.models import job
from app.api.upload import router as upload_router


app = FastAPI(title=settings.APP_NAME)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(upload.router)
app.include_router(jobs.router)
app.include_router(download.router)
app.include_router(upload_router)
