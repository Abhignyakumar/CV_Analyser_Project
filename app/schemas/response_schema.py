from pydantic import BaseModel
from typing import List, Any


class ResumeResponse(BaseModel):
    total_resumes: int
    results: List[Any]