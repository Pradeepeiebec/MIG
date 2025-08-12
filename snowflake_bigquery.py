
import os
import pandas as pd
import snowflake.connector
from google.cloud import bigquery

# === CONFIGURATION === #

# Snowflake config
SNOWFLAKE_USER = "PRADEEPSDATAENGINEER"
SNOWFLAKE_PASSWORD = "Snowflake@916068"
SNOWFLAKE_ACCOUNT = "DWNQKIU-IE24116"
SNOWFLAKE_DATABASE = "WEATHER_DATA_DB"
SNOWFLAKE_SCHEMA = "WEATHER_SCHEMA"
SNOWFLAKE_WAREHOUSE = ""
SNOWFLAKE_QUERY = "SELECT * FROM WEATHER_DATA"

# BigQuery config
GCP_PROJECT = "pradeepgcp-463206"
BQ_DATASET = "bigquery"
BQ_TABLE = "snowflake_bigqueryconnect"
#GOOGLE_APPLICATION_CREDENTIALS_PATH = "gs://scripts_migration/pradeepgcp-463206-ff9c294c545a.json"

# === MAIN LOGIC === #

def fetch_data_from_snowflake():
    conn = snowflake.connector.connect(
        user=SNOWFLAKE_USER,
        password=SNOWFLAKE_PASSWORD,
        account=SNOWFLAKE_ACCOUNT,
        warehouse=SNOWFLAKE_WAREHOUSE,
        database=SNOWFLAKE_DATABASE,
        schema=SNOWFLAKE_SCHEMA
    )

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM WEATHER_DATA")
    data = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    df = pd.DataFrame(data, columns=columns)
    cursor.close()
    conn.close()
    return df

def load_data_to_bigquery(df):
    #os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_APPLICATION_CREDENTIALS_PATH
    client = bigquery.Client(GCP_PROJECT)

    table_id = f"{GCP_PROJECT}.{BQ_DATASET}.{BQ_TABLE}"

    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_TRUNCATE",  # or "WRITE_APPEND"
        autodetect=True
    )

    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()  # Wait for the job to complete
    print(f"Loaded {df.shape[0]} rows into {table_id}.")

def main():
    print("Fetching data from Snowflake...")
    df = fetch_data_from_snowflake()
    print("Uploading to BigQuery...")
    load_data_to_bigquery(df)
    print("✅ Data transferred successfully.")

if __name__ == "__main__":
    main()