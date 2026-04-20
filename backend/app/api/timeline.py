from fastapi import APIRouter

router = APIRouter()


# =====================================================
# TIMELINE DATA (Mock — Later PostgreSQL)
# =====================================================

timeline_data = {

    "alpha": {

        "start_date": "2026-04-01",

        "deadline": "2026-06-30",

        "duration_days": 90,

        "planned_progress": 75,

        "actual_progress": 65,

        "milestones": [

            {
                "title": "Authentication Design",
                "date": "2026-04-10",
                "status": "Completed"
            },

            {
                "title": "JWT Integration",
                "date": "2026-05-01",
                "status": "Completed"
            },

            {
                "title": "OAuth Setup",
                "date": "2026-05-20",
                "status": "In Progress"
            },

            {
                "title": "Security Testing",
                "date": "2026-06-15",
                "status": "Pending"
            }

        ]
    },

    "beta": {

        "start_date": "2026-04-15",

        "deadline": "2026-07-15",

        "duration_days": 90,

        "planned_progress": 60,

        "actual_progress": 52,

        "milestones": [

            {
                "title": "Vector DB Setup",
                "date": "2026-04-25",
                "status": "Completed"
            },

            {
                "title": "Embedding Integration",
                "date": "2026-05-10",
                "status": "Completed"
            },

            {
                "title": "Chat API",
                "date": "2026-05-25",
                "status": "In Progress"
            }

        ]
    },

    "gamma": {

        "start_date": "2026-04-20",

        "deadline": "2026-08-01",

        "duration_days": 100,

        "planned_progress": 80,

        "actual_progress": 78,

        "milestones": [

            {
                "title": "UI Design",
                "date": "2026-05-05",
                "status": "Completed"
            },

            {
                "title": "Charts Integration",
                "date": "2026-05-30",
                "status": "In Progress"
            }

        ]
    }

}


# =====================================================
# GET TIMELINE
# =====================================================

@router.get("/timeline/{project_id}")

def get_timeline(project_id: str):

    return timeline_data.get(project_id, {})