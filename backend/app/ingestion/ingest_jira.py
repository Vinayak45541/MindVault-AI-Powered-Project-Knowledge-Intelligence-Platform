import json

from app.vector_db.chroma_client import collection
from app.vector_db.embedding_model import get_embedding


def ingest_jira(file_path):

    with open(file_path, "r") as f:

        data = json.load(f)

    for record in data:

        text = (
            record["title"]
            + " "
            + record["description"]
        )

        embedding = get_embedding(text)

        collection.add(

            documents=[text],

            embeddings=[embedding],

            metadatas=[

                {
                    "project_id":
                    record["project_id"],

                    "module":
                    record["module"],

                    "type":
                    record["knowledge_type"],

                    "priority":
                    record["priority"],

                    "status":
                    record["status"]
                }

            ],

            ids=[record["ticket_id"]]
        )

    print("Jira data ingested.")