**** 📌 Overview ****
This project demonstrates an end-to-end data migration pipeline where data is:

Extracted from a REST API.

Loaded into Snowflake.

Migrated from Snowflake to Google BigQuery .

The pipeline ensures efficient handling of large datasets, supports schema management, and maintains data integrity during the migration process.

**** 🛠️ Tech Stack ****
Python 3.x

PySpark

Snowflake Connector for Python

Snowflake SQL

Google BigQuery Client

Google Cloud Storage (GCS)

REST API (Source System)

**** 🚀 How It Works ****
Data Extraction (API)

Connects to the REST API using Python requests.

Fetches data in JSON/CSV format.

Performs basic transformations and saves locally or directly streams to Snowflake.

Load into Snowflake

Uses snowflake.connector .

Creates target tables if not exists.

Bulk inserts data into Snowflake staging and production tables.

Migrate to BigQuery 

Reads data from Snowflake using python.

Applies any transformation or schema mapping.

Writes data to BigQuery using the BigQuery Connector for Spark.



