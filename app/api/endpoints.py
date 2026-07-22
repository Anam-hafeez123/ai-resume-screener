from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
import os
import json

from app.db.database import get_db
from app.models.db_models import Resume, JobDescription
from app.nlp.parser import extract_text_from_pdf, extract_text_from_docx, extract_skills
from app.nlp.matcher import calculate_semantic_score

# Define router variable so app/main.py can import it
router = APIRouter()

@router.post("/job-description")
def add_job_description(title: str, text: str, db: Session = Depends(get_db)):
    job = JobDescription(title=title, text=text)
    db.add(job)
    db.commit()
    db.refresh(job)
    return {"id": job.id, "title": job.title, "message": "Job Description saved successfully"}

@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    contents = await file.read()
    
    if file.filename.endswith(".pdf"):
        extracted_text = extract_text_from_pdf(contents)
    elif file.filename.endswith(".docx"):
        extracted_text = extract_text_from_docx(contents)
    else:
        raise HTTPException(status_code=400, detail="Unsupported file format. Upload PDF or DOCX.")

    extracted_skills = extract_skills(extracted_text)

    # Safely handle database model attribute names
    resume_kwargs = {"filename": file.filename}
    if hasattr(Resume, 'text'):
        resume_kwargs['text'] = extracted_text
    elif hasattr(Resume, 'raw_text'):
        resume_kwargs['raw_text'] = extracted_text
    elif hasattr(Resume, 'content'):
        resume_kwargs['content'] = extracted_text

    if hasattr(Resume, 'extracted_skills'):
        resume_kwargs['extracted_skills'] = extracted_skills

    resume = Resume(**resume_kwargs)
    db.add(resume)
    db.commit()
    db.refresh(resume)

    return {
        "id": resume.id,
        "filename": resume.filename,
        "extracted_skills": extracted_skills
    }

@router.post("/score/{resume_id}/{job_id}")
def score_resume(resume_id: int, job_id: int, db: Session = Depends(get_db)):
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    job = db.query(JobDescription).filter(JobDescription.id == job_id).first()

    if not resume or not job:
        raise HTTPException(status_code=404, detail="Resume or Job Description not found")

    resume_text = getattr(resume, 'text', None) or getattr(resume, 'raw_text', None) or getattr(resume, 'content', '') or ""
    job_text = getattr(job, 'text', None) or getattr(job, 'description', '') or ""

    try:
        semantic_score = calculate_semantic_score(resume_text, job_text)
    except Exception:
        semantic_score = 0.0

    skills = getattr(resume, 'extracted_skills', []) or []
    if isinstance(skills, str):
        try:
            skills = json.loads(skills)
        except Exception:
            skills = [s.strip() for s in skills.split(",") if s.strip()]

    resume_skills = set(skills)
    matched_skills = [skill for skill in resume_skills if isinstance(skill, str) and skill.lower() in job_text.lower()]
    missing_skills = list(resume_skills - set(matched_skills))

    return {
        "resume_id": resume_id,
        "job_id": job_id,
        "match_percentage": round(semantic_score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
