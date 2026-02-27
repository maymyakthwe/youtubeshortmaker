import uuid
from app.db.database import SessionLocal
from app.models.job import Job


def create_job(filename: str):
    db = SessionLocal()

    job_id = str(uuid.uuid4())

    db_job = Job(id=job_id, filename=filename, status="processing", progress=0)

    db.add(db_job)
    db.commit()
    db.close()

    return job_id


def get_job(job_id: str):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()
    db.close()
    return job


def complete_job(job_id: str, result: str):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()

    if job:
        job.status = "completed"
        job.result = result
        db.commit()

    db.close()


def update_progress(job_id: str, value: int):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()

    if job:
        job.progress = value
        db.commit()

    db.close()
