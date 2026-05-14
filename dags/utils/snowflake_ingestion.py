from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator

def create_copy_task(
    task_id,
    table_name,
    file_pattern,
    stage="@cap_db.raw.cap_stage",
    conn_id="snowflake_conn"
):
    sql = f"""
        COPY INTO {table_name}
        FROM {stage}
        PATTERN='{file_pattern}'
        FILE_FORMAT = (
            TYPE = CSV
            FIELD_OPTIONALLY_ENCLOSED_BY='"'
            SKIP_HEADER = 1
        )
        ON_ERROR = 'CONTINUE'
        FORCE = FALSE;
    """

    return SnowflakeOperator(
        task_id=task_id,
        snowflake_conn_id=conn_id,
        sql=sql,
    )