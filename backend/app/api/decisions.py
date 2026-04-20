from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud


router = APIRouter()


# =====================================================
# GET RECENT DECISIONS
# =====================================================

@router.get("/decisions/{project_id}")

def get_recent_decisions(
    project_id: str,
    limit: int = 5,
    db: Session = Depends(get_db)
):

    decisions = crud.get_recent_decisions(
        db,
        project_id,
        limit
    )

    result = []

    for decision in decisions:

        result.append({

            "decision_id":
            decision.decision_id,

            "module":
            decision.module,

            "decision_text":
            decision.decision_text,

            "reason":
            decision.reason,

            "source_type":
            decision.source_type,

            "decision_date":
            str(decision.decision_date)

        })

    return result



# =====================================================
# GET DECISIONS BY MODULE
# =====================================================

@router.get("/decisions/{project_id}/{module_id}")

def get_module_decisions(

    project_id: str,
    module_id: str,
    db: Session = Depends(get_db)

):

    decisions = crud.get_module_decisions(

        db,
        project_id,
        module_id

    )

    result = []

    for d in decisions:

        result.append({

            "decision_id":
                d.decision_id,

            "module":
                d.module,

            "decision_text":
                d.decision_text,

            "reason":
                d.reason,

            "source_type":
                d.source_type,

            "decision_date":
                str(d.decision_date)

        })

    return result