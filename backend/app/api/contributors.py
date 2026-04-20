from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud


router = APIRouter()


# =====================================================
# GET CONTRIBUTORS BY PROJECT (SQLAlchemy VERSION)
# =====================================================

@router.get("/contributors/{project_id}")

def get_contributors_by_project(
    project_id: str,
    db: Session = Depends(get_db)
):

    contributors = crud.get_contributors(
        db,
        project_id
    )

    result = []

    for contributor in contributors:

        result.append({

            "id": contributor.id,

            "name": contributor.name,

            "role": contributor.role

        })

    return result