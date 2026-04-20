# =====================================================
# PROGRESS CALCULATION ENGINE
# =====================================================

from app.api.modules import modules_data


def calculate_project_progress(project_id: str):

    modules = modules_data.get(project_id, [])

    if not modules:
        return 0

    total_progress = 0

    for module in modules:

        total_progress += module["progress"]

    average_progress = total_progress / len(modules)

    return round(average_progress, 2)


def calculate_overall_status(project_id: str):

    progress = calculate_project_progress(project_id)

    if progress == 100:

        return "Completed"

    elif progress >= 70:

        return "On Track"

    elif progress >= 40:

        return "At Risk"

    else:

        return "Delayed"