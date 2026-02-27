from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from app.services.job_service import get_job
from app.core.config import settings
import os

router = APIRouter(prefix="/download", tags=["Download"])


@router.get("/{job_id}")
def download_file(job_id: str):
    job = get_job(job_id)

    if not job or job.status != "completed":
        raise HTTPException(status_code=404, detail="File not ready")

    file_path = os.path.join(job.result)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File missing")

    return FileResponse(file_path, media_type="video/mp4", filename=job.result)
