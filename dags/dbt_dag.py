from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.bash import BashOperator
from datetime import datetime

from cosmos import DbtTaskGroup, ProjectConfig, ProfileConfig

DBT_PROJECT_PATH = "/opt/airflow/dbt"

with DAG(
    dag_id="cosmos_dbt_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    # Dummy task
    load_raw = EmptyOperator(task_id="load_raw")

    # dbt run
    dbt_run = DbtTaskGroup(
        group_id="dbt_run",
        project_config=ProjectConfig(
            dbt_project_path=DBT_PROJECT_PATH,
        ),
        profile_config=ProfileConfig(
            profile_name="capstone_profile",
            target_name="dev",
            profiles_yml_filepath=f"{DBT_PROJECT_PATH}/profiles.yml",
        ),
    )

    # dbt test (separate task)
    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="cd /opt/airflow/dbt && dbt test"
    )

    # Flow
    load_raw >> dbt_run >> dbt_test