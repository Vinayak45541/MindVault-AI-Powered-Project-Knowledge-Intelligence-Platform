from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud


router = APIRouter()


# =====================================================
# DASHBOARD API (PostgreSQL VERSION)
# =====================================================

@router.get("/dashboard/{project_id}")

def get_dashboard(
    project_id: str,
    db: Session = Depends(get_db)
):

    # Get project
    project = crud.get_project(
        db,
        project_id
    )

    if not project:

        return {
            "error": "Project not found"
        }


    # Get modules
    modules = crud.get_modules(
        db,
        project_id
    )


    # Calculate progress
    total_modules = len(modules)

    if total_modules == 0:

        project_progress = 0

    else:

        project_progress = int(

            sum(
                m.progress
                for m in modules
            ) / total_modules

        )


    # Status logic
    overall_status = (

        "On Track"
        if project_progress >= 70
        else "Behind Schedule"

    )


    return {

    "project_id":
        project.project_id,

    "project_name":
        project.project_name,

    "duration_days":
        project.duration_days,

    "status":
        project.status,

    "client":
        "Acme Corp",

    "owner":
        "Arjun",

    "priority":
        "High",

    "total_modules":
        total_modules,

    "project_progress":
        project_progress,

    "overall_status":
        overall_status

}