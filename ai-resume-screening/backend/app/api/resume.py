from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import io
import magic

from .. import crud, models, schemas
from ..core.database import get_db
from ..services.minio_service import MinioService
from ..utils.resume_parser import extract_text_from_pdf, extract_text_from_docx, parse_resume_data
from ...ai_engine.embedding import generate_embedding

router = APIRouter()
minio_service = MinioService()

@router.post("/upload-resume", response_model=schemas.UploadResumeResponse, status_code=status.HTTP_201_CREATED)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    file_content = await file.read()
    file_like_object = io.BytesIO(file_content)

    mime_type = magic.from_buffer(file_content, mime=True)

    extracted_text = ""
    if mime_type == "application/pdf":
        extracted_text = extract_text_from_pdf(file_like_object)
    elif mime_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        extracted_text = extract_text_from_docx(file_like_object)
    else:
        raise HTTPException(status_code=400, detail="Unsupported file type. Only PDF and DOCX are allowed.")

    # Parse structured data from resume text
    parsed_data = parse_resume_data(extracted_text)

    # Generate embedding for the resume content
    resume_embedding = generate_embedding(extracted_text).tolist()

    # Upload to MinIO
    object_name = f"resumes/{file.filename}"
    filepath = minio_service.upload_file(object_name, io.BytesIO(file_content), len(file_content), mime_type)

    # Save resume metadata to DB
    resume_create = schemas.ResumeCreate(
        filename=file.filename,
        filepath=filepath,
        content=extracted_text,
        parsed_data=parsed_data,
        embedding=resume_embedding
    )
    db_resume = crud.create_resume(db=db, resume=resume_create)

    return {"message": "Resume uploaded and processed successfully", "resume_id": db_resume.id, "filename": db_resume.filename}

@router.get("/candidates", response_model=List[schemas.Resume])
async def get_all_resumes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    resumes = crud.get_resumes(db, skip=skip, limit=limit)
    return resumes

@router.get("/candidate/{resume_id}", response_model=schemas.Resume)
async def get_single_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    db_resume = crud.get_resume(db, resume_id=resume_id)
    if db_resume is None:
        raise HTTPException(status_code=404, detail="Resume not found")
    return db_resume
