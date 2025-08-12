import requests
import pandas as pd
from snowflake.connector import connect

# Config
API_URL = 'https://api.weatherbit.io/v2.0/current?lat=53.7654&lon=-174.6655&key=a3253e4011ac4268bb1c73d7d1e5e8b1&units=I'

# 1. Fetch API
response = requests.get(API_URL)
response.raise_for_status()
json_data = response.json()

# 2. Extract the "data" list and normalize it
weather_data = json_data['data']  # this is a list of dicts
df = pd.json_normalize(weather_data)

# Optional: clean column names
df.columns = df.columns.str.strip().str.lower().str.replace('.', '_')

# 3. Show available columns (to debug)
print("Available columns:")
print(df.columns.tolist())

# 4. Connect to Snowflake
conn = connect(
    user='PRADEEPSDATAENGINEER',
    password='Snowflake@916068',
    account='DWNQKIU-IE24116',
    database='WEATHER_DATA_DB',
    schema='WEATHER_SCHEMA'
)
cur = conn.cursor()

# 5. Insert into Snowflake
sql = """
INSERT INTO WEATHER_DATA (
    CITY_NAME, STATE_CODE,COUNTRY_CODE, LAT, LON, TEMP, WEATHER_DESCRIPTION, WEATHER_ICON
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

for _, row in df.iterrows():
    cur.execute(sql, (
        row['city_name'],
        row['state_code'],  # this is now available!
        row['country_code'],
        row['lat'],
        row['lon'],
        row['temp'],
        row['weather_description'],
        row['weather_icon']
    ))

conn.commit()
cur.close()
conn.close()
print("✅ Data inserted into Snowflake.")
