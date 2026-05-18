from fastapi import FastAPI

from app.api.routes.upload import router as upload_router
from app.api.routes.query import router as query_router
from app.api.routes.health import router as health_router

app = FastAPI(
    title="CV Analyzer"
)

app.include_router(upload_router)
app.include_router(query_router)
app.include_router(health_router)


@app.get("/")
async def root():
    return {
        "message": "CV Analyzer Running"
    }