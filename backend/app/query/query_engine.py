from app.vector_db.chroma_client import collection
from app.vector_db.embedding_model import get_embedding

import requests
from app.core.config import settings



# =========================
# VECTOR SEARCH
# =========================

def search_knowledge(question, top_k=5):

    embedding = get_embedding(question)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=top_k
    )

    documents = results.get("documents", [])

    if documents and len(documents) > 0:
        return documents[0]

    return []



# =========================
# PRIMARY API (API_KEY_1)
# =========================

def call_api_key_1(context, question):

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.API_KEY_1}",
        "Content-Type": "application/json"
    }

    prompt = f"""
Use the following project knowledge.

Context:
{context}

Question:
{question}

Answer:
"""

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        print("API_KEY_1 Status:", response.status_code)

        if response.status_code == 200:

            data = response.json()

            return data["choices"][0]["message"]["content"]

        else:

            print("API_KEY_1 Error:", response.text)

            return None

    except Exception as e:

        print("API_KEY_1 Exception:", str(e))

        return None



# =========================
# BACKUP API (API_KEY_2)
# =========================

def call_api_key_2(context, question):

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.API_KEY_2}",
        "Content-Type": "application/json"
    }

    prompt = f"""
Use the following project knowledge.

Context:
{context}

Question:
{question}

Answer:
"""

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        print("API_KEY_2 Status:", response.status_code)

        if response.status_code == 200:

            data = response.json()

            return data["choices"][0]["message"]["content"]

        else:

            print("API_KEY_2 Error:", response.text)

            return None

    except Exception as e:

        print("API_KEY_2 Exception:", str(e))

        return None



# =========================
# RAG PIPELINE
# =========================

def run_rag_pipeline(question):

    context_docs = search_knowledge(question)

    context = "\n".join(context_docs)

    response = call_api_key_1(context, question)

    if response:
        return response

    print("Switching to backup API...")

    response = call_api_key_2(context, question)

    if response:
        return response

    return "Both APIs failed to generate a response."



# =========================
# MAIN QUERY ENTRY
# =========================

def ask_question(question, project_id=None):

    print(
        "Query:",
        question,
        "Project:",
        project_id
    )

    response = run_rag_pipeline(question)

    return response