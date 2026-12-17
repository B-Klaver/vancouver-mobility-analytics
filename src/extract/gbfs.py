# external imports
import json
import logging
from datetime import UTC, datetime
from pathlib import Path

import requests

# Local imports
# pyrefly: ignore [missing-import]
from src.config import GBFS_URL, LOG_DIR, RAW_DATA_DIR, TIMESTAMP_FORMAT

logger = logging.getLogger(__name__)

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
    file_path = folder / f"{timestamp}.json"
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    return file_path

# Extract feed names and URLs
#data = fetch_gbfs_feed()

    

# Run this code when I execute the script, but don't run it when I import the script.
def main():
    logger.info("Fetching GBFS data feed...")
    data = fetch_gbfs_feed()
    logger.info("Data fetch successful...")
    file_path = save_raw_response(data, "gbfs_catalog")
    logger.info(f"Saved JSON file to {file_path}")
    logger.info("Data extraction complete...")

if __name__ == "__main__":
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    # Configure logging once at the application entry point
    logging.basicConfig(
        level=logging.INFO,  # Minimum level to capture (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(),  # Prints logs to the console
            logging.FileHandler(LOG_DIR / "gbfs.log", encoding="utf-8"),  # Saves logs to a file
        ],
    )
    main()