from pydantic import BaseModel
from typing import List


class ResumeModel(BaseModel):
    candidate_name: str
    experience: int
    skills: List[str]
    resume_text: str
    file_name: str