from langchain_community.vectorstores import Chroma
from app.services.embedding_service import embedding_model
from app.core.config import CHROMA_DB_DIR

vector_db = Chroma(
    persist_directory=CHROMA_DB_DIR,
    embedding_function=embedding_model
)