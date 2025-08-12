import requests
import pandas as pd
from google.cloud import bigquery

# 1. Configuration
API_URL = "https://api.weatherbit.io/v2.0/current?lat=58.7721&lon=-109.6386&key=a3253e4011ac4268bb1c73d7d1e5e8b1&units=I"
PROJECT_ID = "pradeepgcp-463206"
DATASET_ID = "bigquery"
TABLE_ID = "api_connect"

# 2. Call the API
response = requests.get(API_URL)
response.raise_for_status()  # Fail fast on bad request

# 3. Normalize JSON data
json_data = response.json()
records = json_data["data"]
df = pd.json_normalize(records)

# 4. Select and rename necessary fields (match BQ schema)
df = df.rename(columns={
    "city_name": "CITY_NAME",
    "state_code": "STATE_CODE",
    "country_code": "COUNTRY_CODE",
    "lat": "LAT",
    "lon": "LON",
    "temp": "TEMP",
    "weather.description": "WEATHER_DESCRIPTION",
    "weather.icon": "WEATHER_ICON",
    "datetime": "DATETIME"
})

# 5. Keep only required columns
columns = [
    "CITY_NAME", "COUNTRY_CODE", "LAT", "LON", "STATE_CODE",
    "TEMP", "WEATHER_DESCRIPTION", "WEATHER_ICON", "DATETIME"
]
df = df[columns]

# 6. Upload to BigQuery
client = bigquery.Client(project=PROJECT_ID)
table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

df["LAT"] = df["LAT"].astype(str)
df["LON"] = df["LON"].astype(str)
df["TEMP"] = df["TEMP"].astype(str)

job = client.load_table_from_dataframe(df, table_ref)
job.result()  # Wait for the job to complete

print("✅ Data loaded into BigQuery successfully.")
