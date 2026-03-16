from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import crud, models, schemas
from ..core.database import get_db
from ...ai_engine.embedding import generate_embedding

router = APIRouter()

@router.post("/create-job", response_model=schemas.JobCreateResponse, status_code=status.HTTP_201_CREATED)
async def create_job(
    job: schemas.JobBase,
    db: Session = Depends(get_db)
):
    job_embedding = generate_embedding(job.description).tolist()
    job_create = schemas.JobCreate(
        title=job.title,
        description=job.description,
        embedding=job_embedding
    )
    db_job = crud.create_job(db=db, job=job_create)
    return {"message": "Job created successfully", "job_id": db_job.id, "title": db_job.title}

@router.get("/jobs", response_model=List[schemas.Job])
async def get_all_jobs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    jobs = crud.get_jobs(db, skip=skip, limit=limit)
    return jobs

@router.get("/job/{job_id}", response_model=schemas.Job)
async def get_single_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    db_job = crud.get_job(db, job_id=job_id)
    if db_job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return db_job
