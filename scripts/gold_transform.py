import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# DB credentials
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# DB connection
engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

gold_path = Path("/opt/airflow/data/gold")
gold_path.mkdir(parents=True, exist_ok=True)

# Read silver layer data
query = "SELECT * FROM silver_crypto_prices"

df = pd.read_sql(query, engine)

print("Silver Data:")
print(df)

# Gold aggregations
gold_df = (
    df.groupby("coin")
    .agg(
        price_usd = ("price_usd","last"),
        avg_price_usd=("price_usd", "mean"),
        max_price_usd=("price_usd", "max"),
        avg_market_cap=("market_cap_usd", "mean"),
        avg_24h_change=("change_24h_pct", "mean")
    )
    .reset_index()
)

print("\nGold Layer:")
print(gold_df)

# Save to PostgreSQL
gold_df.to_sql(
    "gold_crypto_summary",
    engine,
    if_exists="replace",
    index=False
)

print("\nGold layer loaded successfully!")