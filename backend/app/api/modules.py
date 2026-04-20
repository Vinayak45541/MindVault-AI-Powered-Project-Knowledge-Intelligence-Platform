from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud

router = APIRouter()



# =====================================================
# GET MODULES BY PROJECT (WITH TECHNOLOGIES)
# =====================================================

@router.get("/modules/{project_id}")

def get_modules_by_project(

    project_id: str,
    db: Session = Depends(get_db)

):

    # Get modules from DB
    modules = crud.get_modules(

        db,
        project_id

    )

    result = []



    for module in modules:

        # Get technologies for this module
        technologies = crud.get_module_technologies(

            db,
            module.module_id

        )



        result.append({

            "module_id":
                module.module_id,

            "name":
                module.name,

            "description":
                module.description,

            "status":
                module.status,

            "progress":
                module.progress,

            "technologies":
                technologies,

            "last_updated":
                str(module.last_updated)

        })



    return result