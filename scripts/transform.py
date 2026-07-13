import json
import pandas as pd
from pathlib import Path
from datetime import datetime
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# PostgreSQL credentials
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Create DB engine
engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Bronze path
#bronze_path = Path("data/bronze")
bronze_path = Path("/opt/airflow/data/bronze")
silver_path = Path("/opt/airflow/data/silver")

silver_path.mkdir(parents=True, exist_ok=True)

# Get latest JSON file
latest_file = max(bronze_path.glob("*.json"), key=lambda f: f.stat().st_mtime)

print(f"Processing file: {latest_file}")

# Read JSON
with open(latest_file, "r") as f:
    raw_data = json.load(f)

# Transform data
records = []

for values in raw_data:
    records.append({
        "timestamp": datetime.now(),
        "coin": values.get("id"),
        "price_usd": values.get("current_price"),
        "market_cap_usd": values.get("market_cap"),
        "change_24h_pct": values.get("price_change_percentage_24h")
    })

# Create DataFrame
df = pd.DataFrame(records)

print(df)

# Create silver directory
silver_path = Path("data/silver")
silver_path.mkdir(parents=True, exist_ok=True)

# Save parquet
parquet_file = silver_path / "crypto_cleaned.parquet"
df.to_parquet(parquet_file, index=False)

print(f"Parquet saved at: {parquet_file}")

# Load into PostgreSQL
df.to_sql(
    "silver_crypto_prices",
    engine,
    if_exists="append",
    index=False
)

print("Data loaded into PostgreSQL successfully!")