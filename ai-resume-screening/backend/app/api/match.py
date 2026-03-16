from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import json

from .. import crud, models, schemas
from ..core.database import get_db
from ...ai_engine.matcher import calculate_cosine_similarity
from ...ai_engine.ranking import rank_candidates
from ...ai_engine.embedding import generate_embedding

router = APIRouter()

@router.post("/match-resumes", response_model=List[schemas.CandidateRanking])
async def match_resumes(
    match_request: schemas.MatchResumesRequest,
    db: Session = Depends(get_db)
):
    job = crud.get_job(db, job_id=match_request.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    all_resumes = crud.get_resumes(db) # Get all uploaded resumes
    if not all_resumes:
        raise HTTPException(status_code=404, detail="No resumes uploaded yet")

    job_embedding = json.loads(job.embedding)
    candidate_scores = []

    for resume in all_resumes:
        resume_embedding = json.loads(resume.embedding)
        score = calculate_cosine_similarity(job_embedding, resume_embedding)
        # For simplicity, explanation is basic. In a real system, this would be more detailed.
        explanation = f"Resume matched with a score of {score:.2f} based on AI embedding similarity."

        candidate_scores.append({
            "resume_id": resume.id,
            "filename": resume.filename,
            "match_score": int(score * 100), # Convert to percentage
            "explanation": explanation
        })

    # Rank candidates
    ranked_candidates = rank_candidates(candidate_scores)

    # Store matches in DB (optional, depending on whether we want to persist all match results)
    # For now, just return the ranked list.
    # If persistence is needed, iterate ranked_candidates and create CandidateMatch objects.

    return ranked_candidates

@router.get("/candidate-detail/{resume_id}/{job_id}", response_model=schemas.CandidateDetail)
async def get_candidate_detail(
    resume_id: int,
    job_id: int,
    db: Session = Depends(get_db)
):
    resume = crud.get_resume(db, resume_id=resume_id)
    job = crud.get_job(db, job_id=job_id)

    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # Recalculate match score and explanation for detail view if not stored
    # Or retrieve from CandidateMatch table if it was persisted
    resume_embedding = json.loads(resume.embedding)
    job_embedding = json.loads(job.embedding)
    score = calculate_cosine_similarity(job_embedding, resume_embedding)
    explanation = f"Resume matched with a score of {score:.2f} based on AI embedding similarity."

    # Create a dummy CandidateMatch object for response, or retrieve if persisted
    candidate_match = schemas.CandidateMatch(
        id=0, # Dummy ID
        resume_id=resume_id,
        job_id=job_id,
        match_score=int(score * 100),
        explanation=explanation,
        match_date=resume.upload_date # Use resume upload date as match date for simplicity
    )

    return schemas.CandidateDetail(
        resume=resume,
        job=job,
        match=candidate_match,
        parsed_data=schemas.ParsedResumeData(**json.loads(resume.parsed_data))
    )
