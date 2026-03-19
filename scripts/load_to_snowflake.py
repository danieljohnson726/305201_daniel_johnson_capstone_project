import snowflake.connector

conn = snowflake.connector.connect(
    user='305201UST',
    password='Blue&Bright123',
    account='RVFFYZW-JS72261',
    warehouse='compute_wh',
    database='cap_db',
    schema='raw'
)

cur = conn.cursor()

cur.execute("create stage if not exists cap_stage")

cur.execute("put file:///opt/airflow/data/nations.csv @cap_stage auto_compress=true")

cur.execute("""
copy into nation
from @cap_stage
file_format = (type=csv skip_header=1)
""")

cur.close()
conn.close()