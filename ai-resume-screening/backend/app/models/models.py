from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    filepath = Column(String)
    content = Column(Text)
    parsed_data = Column(JSON)
    embedding = Column(JSON) # Store as JSON string for simplicity, convert to array for FAISS
    upload_date = Column(DateTime, default=datetime.utcnow)

    candidate_matches = relationship("CandidateMatch", back_populates="resume")

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    embedding = Column(JSON) # Store as JSON string for simplicity, convert to array for FAISS
    created_date = Column(DateTime, default=datetime.utcnow)

    candidate_matches = relationship("CandidateMatch", back_populates="job")

class CandidateMatch(Base):
    __tablename__ = "candidate_matches"

    id = Column(Integer, primary_key=True, index=True)
    resume_id = Column(Integer, ForeignKey("resumes.id"))
    job_id = Column(Integer, ForeignKey("jobs.id"))
    match_score = Column(Integer)
    explanation = Column(Text)
    match_date = Column(DateTime, default=datetime.utcnow)

    resume = relationship("Resume", back_populates="candidate_matches")
    job = relationship("Job", back_populates="candidate_matches")
