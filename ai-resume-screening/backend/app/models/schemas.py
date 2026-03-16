from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class ResumeBase(BaseModel):
    filename: str
    filepath: str

class ResumeCreate(ResumeBase):
    content: str
    parsed_data: Dict[str, Any]
    embedding: List[float]

class Resume(ResumeBase):
    id: int
    parsed_data: Dict[str, Any]
    upload_date: datetime

    class Config:
        from_attributes = True

class JobBase(BaseModel):
    title: str
    description: str

class JobCreate(JobBase):
    embedding: List[float]

class Job(JobBase):
    id: int
    created_date: datetime

    class Config:
        from_attributes = True

class CandidateMatchBase(BaseModel):
    resume_id: int
    job_id: int
    match_score: int
    explanation: str

class CandidateMatchCreate(CandidateMatchBase):
    pass

class CandidateMatch(CandidateMatchBase):
    id: int
    match_date: datetime

    class Config:
        from_attributes = True

class ParsedResumeData(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    education: Optional[List[Dict[str, Any]]] = None
    experience: Optional[List[Dict[str, Any]]] = None
    skills: Optional[List[str]] = None
    # Add other fields as needed

class UploadResumeResponse(BaseModel):
    message: str
    resume_id: int
    filename: str

class MatchResumesRequest(BaseModel):
    job_id: int

class CandidateRanking(BaseModel):
    resume_id: int
    filename: str
    match_score: int
    explanation: str

class CandidateDetail(BaseModel):
    resume: Resume
    job: Job
    match: CandidateMatch
    parsed_data: ParsedResumeData

class JobCreateResponse(BaseModel):
    message: str
    job_id: int
    title: str
