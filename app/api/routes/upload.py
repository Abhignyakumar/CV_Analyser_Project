from typing import List
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from typing import List

import os
import uuid

from app.utils.parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)

from app.utils.experience_extractor import (
    extract_experience
)

from app.repository.resume_repository import (
    insert_resume
)

from app.services.vector_service import (
    vector_db
)

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/")
async def upload_resumes(
    files: List[UploadFile] = File(...)
):

    uploaded_files = []

    try:

        for file in files:

            file_extension = file.filename.split(".")[-1].lower()

            if file_extension not in ["pdf", "docx"]:

                raise HTTPException(
                    status_code=400,
                    detail=f"{file.filename} is not supported"
                )

            unique_filename = (
                f"{uuid.uuid4()}.{file_extension}"
            )

            file_path = os.path.join(
                UPLOAD_DIR,
                unique_filename
            )

            with open(file_path, "wb") as buffer:

                content = await file.read()

                buffer.write(content)

            if file_extension == "pdf":

                resume_text = extract_text_from_pdf(
                    file_path
                )

            else:

                resume_text = extract_text_from_docx(
                    file_path
                )

            experience = extract_experience(
                resume_text
            )

            resume_data = {
                "candidate_name": file.filename,
                "experience": experience,
                "skills": [],
                "resume_text": resume_text,
                "file_name": unique_filename
            }

            await insert_resume(resume_data)

            vector_db.add_texts(
                texts=[resume_text],
                metadatas=[{
                    "candidate_name": file.filename,
                    "experience": experience
                }]
            )

            uploaded_files.append({
                "file_name": file.filename,
                "experience": experience
            })

        return {
            "message": "Multiple resumes uploaded successfully",
            "total_uploaded": len(uploaded_files),
            "files": uploaded_files
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )