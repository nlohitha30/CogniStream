
from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="cognistream_activity_collection",
    start_date=datetime(2026, 12, 16),
    schedule="@daily",
    catchup=False,
    tags=["CogniStream", "Data Collection"],
) as dag:

    github_extraction = BashOperator(
        task_id="github_activity_extraction",
        bash_command=(
            "python /opt/airflow/cognistream/src/generators/github_extractor.py"
        ),
    )

    slack_extraction = BashOperator(
        task_id="slack_activity_extraction",
        bash_command=(
            "python /opt/airflow/cognistream/src/generators/slack_extractor.py"
        ),
    )

    vscode_extraction = BashOperator(
        task_id="vscode_activity_extraction",
        bash_command=(
            "python /opt/airflow/cognistream/src/generators/vscode_extractor.py"
        ),
    )

    github_extraction >> slack_extraction >> vscode_extraction
