import json

from app.vector_db.chroma_client import collection
from app.vector_db.embedding_model import get_embedding


def ingest_slack(file_path):

    with open(file_path, "r") as f:

        data = json.load(f)

    for record in data:

        text = record["message"]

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
                    record["knowledge_type"]
                }

            ],

            ids=[record["message_id"]]
        )

    print("Slack data ingested.")