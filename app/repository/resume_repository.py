from app.core.database import database
from app.core.config import COLLECTION_NAME

collection = database[COLLECTION_NAME]


async def insert_resume(data: dict):
    return await collection.insert_one(data)


async def get_resumes_by_experience(experience: int):
    cursor = collection.find(
        {"experience": {"$gte": experience}},
        {"_id": 0}
    )

    results = []

    async for document in cursor:
        results.append(document)

    return results