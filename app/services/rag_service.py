from app.services.vector_service import vector_db


def search_resumes(query: str):
    results = vector_db.similarity_search(query, k=5)

    return results