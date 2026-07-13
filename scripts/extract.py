import requests
from pathlib import Path
import json
from datetime import datetime

url = "https://api.coingecko.com/api/v3/coins/markets"

# Note: If you are using a Free Demo API key, your URL should look like:
# url = "https://demo.coingecko.com/api/v3/coins/markets"

params = {
    "vs_currency": "usd",
    "ids": "bitcoin,ethereum,solana",
    "order": "market_cap_desc",
    "per_page": 100,
    "page": 1,
    "sparkline": "false",
    "price_change_percentage": "24h"
}

response = requests.get(url, params = params
                       )
data = response.json()

##print(json.dumps(data, indent=4))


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