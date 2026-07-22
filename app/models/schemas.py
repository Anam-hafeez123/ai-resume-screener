from pydantic import BaseModel
from typing import List

class ResumeResponse(BaseModel):
    id: int
    filename: str
    extracted_skills: List[str]

    class Config:
        from_attributes = True

class JobCreate(BaseModel):
    title: str
    text: str

class JobResponse(BaseModel):
    id: int
    title: str
    text: str

    class Config:
        from_attributes = True

class ScoreResponse(BaseModel):
    resume_id: int
    job_id: int
    match_percentage: float
    matched_skills: List[str]
    missing_skills: List[str]

class RankingItem(BaseModel):
    resume_id: int
    filename: str
    match_percentage: float