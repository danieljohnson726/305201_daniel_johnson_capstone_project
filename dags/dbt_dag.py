from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.bash import BashOperator
from datetime import datetime
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator

from utils.snowflake_ingestion import create_copy_task

from cosmos import DbtTaskGroup, ProjectConfig, ProfileConfig

DBT_PROJECT_PATH = "/workspaces/305201_daniel_johnson_capstone_project/dbt"

tables = [
    {"name": "customers", "pattern": ".*customers.*.csv"},
    {"name": "orders", "pattern": ".*orders.*.csv"},
]

with DAG(
    dag_id="cosmos_dbt_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    # setup infra
    setup_infra = BashOperator(
        task_id="setup_infra",
        bash_command=f"cd {DBT_PROJECT_PATH} && dbt run-operation setup_infra"
)


    load_tasks = []

    for t in tables:
        task = create_copy_task(
            task_id=f"load_{t['name']}",
            table_name=f"cap_db.raw.{t['name']}",
            file_pattern=t["pattern"],
        )
        load_tasks.append(task)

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
        bash_command=f"cd {DBT_PROJECT_PATH} && dbt test"
    )

    # Flow
    setup_infra >> load_tasks >> dbt_run >> dbt_test