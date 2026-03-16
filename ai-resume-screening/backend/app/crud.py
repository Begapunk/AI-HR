from sqlalchemy.orm import Session
from .models import models, schemas
import json

def get_resume(db: Session, resume_id: int):
    return db.query(models.Resume).filter(models.Resume.id == resume_id).first()

def get_resumes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Resume).offset(skip).limit(limit).all()

def create_resume(db: Session, resume: schemas.ResumeCreate):
    db_resume = models.Resume(
        filename=resume.filename,
        filepath=resume.filepath,
        content=resume.content,
        parsed_data=json.dumps(resume.parsed_data),
        embedding=json.dumps(resume.embedding)
    )
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    return db_resume

def get_job(db: Session, job_id: int):
    return db.query(models.Job).filter(models.Job.id == job_id).first()

def get_jobs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Job).offset(skip).limit(limit).all()

def create_job(db: Session, job: schemas.JobCreate):
    db_job = models.Job(
        title=job.title,
        description=job.description,
        embedding=json.dumps(job.embedding)
    )
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

def get_candidate_match(db: Session, match_id: int):
    return db.query(models.CandidateMatch).filter(models.CandidateMatch.id == match_id).first()

def get_candidate_matches_by_job(db: Session, job_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.CandidateMatch).filter(models.CandidateMatch.job_id == job_id).offset(skip).limit(limit).all()

def create_candidate_match(db: Session, candidate_match: schemas.CandidateMatchCreate):
    db_match = models.CandidateMatch(
        resume_id=candidate_match.resume_id,
        job_id=candidate_match.job_id,
        match_score=candidate_match.match_score,
        explanation=candidate_match.explanation
    )
    db.add(db_match)
    db.commit()
    db.refresh(db_match)
    return db_match
