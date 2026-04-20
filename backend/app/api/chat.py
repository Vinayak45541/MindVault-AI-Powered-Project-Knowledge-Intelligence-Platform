from fastapi import APIRouter
from pydantic import BaseModel

from app.query.query_engine import ask_question

router = APIRouter()



class QueryRequest(BaseModel):

    question: str
    project_id: str | None = None



@router.post("/chat")

def chat(request: QueryRequest):

    try:

        result = ask_question(

            question=request.question,
            project_id=request.project_id

        )

        return {

            "response": result

        }

    except Exception as e:

        print("CHAT ERROR:")
        print(e)

        return {

            "response": f"ERROR: {str(e)}"

        }