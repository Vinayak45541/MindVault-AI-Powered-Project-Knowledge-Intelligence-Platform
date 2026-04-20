from app.vector_db.chroma_client import collection

results = collection.query(

    query_texts=["JWT authentication"],

    n_results=5

)

print(results)