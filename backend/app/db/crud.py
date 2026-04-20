from sqlalchemy.orm import Session
from sqlalchemy import text   # REQUIRED for raw SQL

from app.db.models import (

    Project,
    Module,
    Contributor,
    Decision

)



# =====================================================
# GET PROJECT
# =====================================================

def get_project(

    db: Session,
    project_id: str

):

    return db.query(Project)\
        .filter(
            Project.project_id == project_id
        ).first()



# =====================================================
# GET MODULES
# =====================================================

def get_modules(

    db: Session,
    project_id: str

):

    return db.query(Module)\
        .filter(
            Module.project_id == project_id
        ).all()



# =====================================================
# GET CONTRIBUTORS
# =====================================================

def get_contributors(

    db: Session,
    project_id: str

):

    return db.query(Contributor)\
        .filter(
            Contributor.project_id == project_id
        ).all()



# =====================================================
# GET RECENT DECISIONS
# =====================================================

def get_recent_decisions(

    db: Session,
    project_id: str,
    limit: int = 5

):

    return db.query(Decision)\
        .filter(
            Decision.project_id == project_id
        )\
        .order_by(
            Decision.decision_date.desc()
        )\
        .limit(limit)\
        .all()



# =====================================================
# GET MODULE TECHNOLOGIES (FIXED VERSION)
# =====================================================

def get_module_technologies(

    db: Session,
    module_id: str

):

    query = text(

        """
        SELECT technology
        FROM module_technologies
        WHERE module_id = :module_id
        """

    )



    result = db.execute(

        query,

        {

            "module_id": module_id

        }

    )



    rows = result.fetchall()



    return [

        row[0]
        for row in rows

    ]

# =====================================================
# GET DECISIONS BY MODULE
# =====================================================

def get_module_decisions(

    db: Session,
    project_id: str,
    module_id: str,
    limit: int = 10

):

    return db.query(Decision)\
        .filter(
            Decision.project_id == project_id,
            Decision.module == module_id
        )\
        .order_by(
            Decision.decision_date.desc()
        )\
        .limit(limit)\
        .all()


def get_project_profile(
    db: Session,
    project_id: str
):

    return db.query(ProjectProfile)\
        .filter(
            ProjectProfile.project_id == project_id
        ).first()