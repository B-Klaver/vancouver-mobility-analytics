from src.config import GBFS_URL
from src.extract.gbfs import fetch_gbfs_feed
from src.extract.gbfs import save_raw_response

def main(data_url, subfolder):
    data = fetch_gbfs_feed(GBFS_URL)
    save_raw_response(data, "gbfs_catalog")

