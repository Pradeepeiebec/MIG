from airflow import DAG 
from datetime import datetime,timedelta
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from airflow.operators.dummy import DummyOperator



email = ["pradeepsdataengineer@gmail.com"]
proj_id = "pradeepgcp-463206"
task_id = 1001

default_args = {
    'start_date':days_ago(0),
    'depends_on_past':False,
    'email':email,
    'email_on_failure':True,
    'email_on_retry':False,
    'retry_delay':timedelta(minutes=10)
}

dag=DAG(
    'Migration_sprint_DAG',
    default_args=default_args,
    description='Migration SF to BQ DAG',
    schedule_interval=timedelta(minutes=20),
    catchup=False,
    tags=['API-BQ-SF1']
)

# Dummy Operarators
Initialiazation= DummyOperator(
    task_id = 'start',
    dag=dag
    )

t1 = BashOperator(
    task_id='API_SF_Connect',
    bash_command="""
    pip install --user snowflake-connector-python &&
    gsutil cp gs://scripts_migration/flake_connect.py /tmp/flake_connect.py &&
    python /tmp/flake_connect.py
    """,
    dag=dag
)

t2 = BashOperator(
    task_id='SF_BQ_Connect',
    bash_command="""
    gsutil cp gs://scripts_migration/pradeepgcp-463206-ff9c294c545a.json /tmp/key.json &&
    export GOOGLE_APPLICATION_CREDENTIALS=/tmp/key.json &&
    gsutil cp gs://scripts_migration/snowflake_bigquery.py /tmp/snowflake_bigquery.py &&
    python /tmp/snowflake_bigquery.py
    """,
    dag=dag
)

t3 = BashOperator(
    task_id='API_BQ_Connect',
    bash_command="""
    gsutil cp gs://scripts_migration/Bigquery_connect.py /tmp/Bigquery_connect.py &&
    python /tmp/Bigquery_connect.py
    """,
    dag=dag
)




Initialiazation>>t1>>t2>>t3







