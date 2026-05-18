from typing import TypedDict
from langgraph.graph import StateGraph, END

from app.repository.resume_repository import (
    get_resumes_by_experience
)

from app.services.rag_service import search_resumes


class GraphState(TypedDict):
    question: str
    results: list


async def retrieve_data(state: GraphState):

    question = state["question"]

    import re

    experience_match = re.search(r'(\d+)', question)

    if experience_match:

        experience = int(experience_match.group(1))

        results = await get_resumes_by_experience(experience)

    else:

        vector_results = search_resumes(question)

        results = []

        for item in vector_results:
            results.append({
                "content": item.page_content[:500],
                "metadata": item.metadata
            })

    return {
        "results": results
    }


workflow = StateGraph(GraphState)

workflow.add_node("retrieve_data", retrieve_data)

workflow.set_entry_point("retrieve_data")

workflow.add_edge("retrieve_data", END)

graph = workflow.compile()