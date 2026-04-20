import chromadb

from app.core.config import settings


# Use PersistentClient (modern Chroma way)

client = chromadb.PersistentClient(

    path=settings.CHROMA_DB_PATH

)


collection = client.get_or_create_collection(

    name="project_knowledge"

)