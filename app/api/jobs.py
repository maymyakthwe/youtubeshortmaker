from app.services.job_service import get_job
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("/{job_id}")
def check_job(job_id: str):
    job = get_job(job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "id": job.id,
        "filename": job.filename,
        "status": job.status,
        "progress": job.progress,
        "result": job.result,
    }
