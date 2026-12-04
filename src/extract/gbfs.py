import requests
import json
from pathlib import Path

from src.config import GBFS_URL
from src.config import RAW_DATA_DIR
from src.config import TIMESTAMP_FORMAT
from datetime import datetime

def fetch_gbfs_feed():
    response = requests.get(GBFS_URL, timeout=(3.05, 10))
    response.raise_for_status()
    return response.json()

def save_raw_response(data, subfolder):
    folder = Path(RAW_DATA_DIR, subfolder)

    folder.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)

    
    file_path = folder / f"{timestamp}.json"

    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# Run this code when I execute the script, but don't run it when I import the script.
def main():
    data = fetch_gbfs_feed()
    save_raw_response(data, "gbfs_catalog")

if __name__ == "__main__":
    main()