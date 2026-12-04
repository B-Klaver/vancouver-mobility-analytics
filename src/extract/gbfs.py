# external imports
import json
from datetime import UTC, datetime
from pathlib import Path

import requests

# Local imports
# pyrefly: ignore [missing-import]
from src.config import GBFS_URL, RAW_DATA_DIR, TIMESTAMP_FORMAT


# Fetch the data from GBFS catalog
def fetch_gbfs_feed():
    response = requests.get(GBFS_URL, timeout=(3.05, 10))
    response.raise_for_status()
    return response.json()

# Save the data in JSON format to subfolder
def save_raw_response(data, subfolder):
    folder = Path(RAW_DATA_DIR, subfolder)

    folder.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now(UTC).strftime(TIMESTAMP_FORMAT)

    
    file_path = folder / f"{timestamp}Z.json"

    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# Run this code when I execute the script, but don't run it when I import the script.
def main():
    data = fetch_gbfs_feed()
    save_raw_response(data, "gbfs_catalog")

if __name__ == "__main__":
    main()