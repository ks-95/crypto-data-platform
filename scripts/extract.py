import requests
import json
from datetime import datetime
from pathlib import Path

# API URL
url = "https://api.coingecko.com/api/v3/simple/price"

params = {
    "ids": "bitcoin,ethereum,solana",
    "vs_currencies": "usd",
    "include_market_cap": "true",
    "include_24hr_change": "true"
}

response = requests.get(url, params=params)

data = response.json()

# Timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Create bronze directory
bronze_path = Path("/opt/airflow/data/bronze")
bronze_path.mkdir(parents=True, exist_ok=True)


# Save raw JSON
file_path = bronze_path / f"crypto_raw_{timestamp}.json"

with open(file_path, "w") as f:
    json.dump(data, f, indent=4)

print(f"Raw data saved to {file_path}")