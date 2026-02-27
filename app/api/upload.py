import os
from fastapi import APIRouter, UploadFile, File
from app.core.config import settings
from app.services.job_service import create_job, complete_job, update_progress
import shutil
from fastapi import BackgroundTasks
import shutil
from app.services.processor import process_video


router = APIRouter(prefix="/upload", tags=["Upload"])


def run_processing(job_id: str, input_path: str, output_path: str):
    try:
        process_video(input_path, output_path)

        complete_job(job_id, result=output_path)

    except Exception as e:
        update_progress(job_id, 0)


# Endpoint to upload video and create a processing job
@router.post("/")
async def upload_video(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    job_id = create_job(file.filename)

    background_tasks.add_task(
        run_processing,
        job_id,
        file_path,
        os.path.join(settings.UPLOAD_DIR, f"{job_id}_short.mp4"),
    )

    return {"job_id": job_id, "status": "processing"}
