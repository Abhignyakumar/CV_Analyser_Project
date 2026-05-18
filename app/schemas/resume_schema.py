from pydantic import BaseModel
from typing import List


class ResumeSchema(BaseModel):

    candidate_name: str

    experience: int

    skills: List[str]

    resume_text: str

    file_name: str