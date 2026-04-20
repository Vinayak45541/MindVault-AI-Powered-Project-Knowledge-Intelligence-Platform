from app.vector_db.chroma_client import collection
from app.vector_db.embedding_model import get_embedding


def parse_meetings(file_path):

    meetings = []

    with open(file_path, "r", encoding="utf-8") as f:

        content = f.read()

    blocks = content.split(
        "------------------------------------------------------------"
    )

    for block in blocks:

        if "Discussion:" not in block:
            continue

        lines = block.split("\n")

        meeting_id = None
        project_id = None
        module = None
        discussion_lines = []
        knowledge_type = None

        capture_discussion = False

        for line in lines:

            line = line.strip()

            if line.startswith("Meeting ID:"):
                meeting_id = line.replace(
                    "Meeting ID:", ""
                ).strip()

            elif line.startswith("Project ID:"):
                project_id = line.replace(
                    "Project ID:", ""
                ).strip()

            elif line.startswith("Module:"):
                module = line.replace(
                    "Module:", ""
                ).strip()

            elif line.startswith("Discussion:"):
                capture_discussion = True
                continue

            elif line.startswith("Knowledge Type:"):
                capture_discussion = False
                knowledge_type = line.replace(
                    "Knowledge Type:", ""
                ).strip()

            elif capture_discussion:
                discussion_lines.append(line)

        discussion = " ".join(discussion_lines)

        # Skip empty discussion
        if not discussion:
            continue

        if meeting_id:

            meetings.append(

                {
                    "id": meeting_id,
                    "project_id": project_id,
                    "module": module,
                    "discussion": discussion,
                    "type": knowledge_type
                }

            )

    return meetings


def ingest_meetings(file_path):

    meetings = parse_meetings(file_path)

    for record in meetings:

        text = record["discussion"]

        # Safety check
        if not text:
            continue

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
                    record["type"]
                }

            ],

            ids=[record["id"]]
        )

    print("Meeting data ingested.")