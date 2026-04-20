from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import Text
from sqlalchemy import ForeignKey

from app.db.database import Base


# ================================
# PROJECT TABLE
# ================================

class Project(Base):

    __tablename__ = "projects"

    project_id = Column(
        String,
        primary_key=True
    )

    project_name = Column(String)

    start_date = Column(Date)

    deadline = Column(Date)

    duration_days = Column(Integer)

    status = Column(String)


# ================================
# MODULE TABLE
# ================================

class Module(Base):

    __tablename__ = "modules"

    module_id = Column(
        String,
        primary_key=True
    )

    project_id = Column(
        String,
        ForeignKey("projects.project_id")
    )

    name = Column(String)

    description = Column(Text)

    status = Column(String)

    progress = Column(Integer)

    last_updated = Column(Date)


# ================================
# CONTRIBUTORS TABLE
# ================================

class Contributor(Base):

    __tablename__ = "contributors"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    project_id = Column(
        String,
        ForeignKey("projects.project_id")
    )

    name = Column(String)

    role = Column(String)


# ================================
# DECISIONS TABLE
# ================================

class Decision(Base):

    __tablename__ = "decisions"

    decision_id = Column(
        String,
        primary_key=True
    )

    project_id = Column(
        String,
        ForeignKey("projects.project_id")
    )

    module = Column(String)

    decision_text = Column(Text)

    reason = Column(Text)

    source_type = Column(String)

    decision_date = Column(Date)


class ProjectProfile(Base):

    __tablename__ = "project_profile"

    project_id = Column(
        String,
        ForeignKey("projects.project_id"),
        primary_key=True
    )

    goal = Column(Text)

    objective = Column(Text)

    working = Column(Text)

    highlights = Column(Text)