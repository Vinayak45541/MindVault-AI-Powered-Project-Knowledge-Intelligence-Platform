from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud

router = APIRouter()



@router.get("/profile/{project_id}")

def get_profile(
    project_id: str,
    db: Session = Depends(get_db)
):

    profile = crud.get_project_profile(
        db,
        project_id
    )

    if not profile:

        return {}

    return {

        "goal": profile.goal,

        "objective": profile.objective,

        "working": profile.working,

        "highlights": profile.highlights

    }