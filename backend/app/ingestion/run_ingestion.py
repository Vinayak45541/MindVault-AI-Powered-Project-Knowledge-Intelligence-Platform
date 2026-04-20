import os

from app.ingestion.ingest_slack import ingest_slack
from app.ingestion.ingest_jira import ingest_jira
from app.ingestion.ingest_meetings import ingest_meetings

# FIXED PATH
BASE_DATA_PATH = "data"


def run_project_ingestion(project_folder):

    project_path = os.path.join(
        BASE_DATA_PATH,
        project_folder
    )

    # project_alpha → alpha
    project_short = project_folder.replace(
        "project_",
        ""
    )

    slack_file = os.path.join(
        project_path,
        f"{project_short}_slack.json"
    )

    jira_file = os.path.join(
        project_path,
        f"{project_short}_jira.json"
    )

    meeting_file = os.path.join(
        project_path,
        f"{project_short}_meetings.txt"
    )

    print(f"Ingesting {project_folder}...")

    print("Slack path:", slack_file)
    print("Jira path:", jira_file)
    print("Meeting path:", meeting_file)

    ingest_slack(slack_file)
    ingest_jira(jira_file)
    ingest_meetings(meeting_file)

    print(f"{project_folder} ingestion done.")


def run_all():

    projects = [

        "project_alpha",
        "project_beta",
        "project_gamma"

    ]

    for project in projects:

        run_project_ingestion(project)


if __name__ == "__main__":

    run_all()

    print("Vector DB persisted successfully.")