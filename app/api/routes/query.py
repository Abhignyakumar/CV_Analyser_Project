from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.langgraph_service import graph

router = APIRouter(prefix="/query", tags=["Query"])


class QueryRequest(BaseModel):
    question: str


@router.post("/")
async def query_resumes(request: QueryRequest):

    try:

        response = await graph.ainvoke({
            "question": request.question
        })

        return {
            "results": response["results"]
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )