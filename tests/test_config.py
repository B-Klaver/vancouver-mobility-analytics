from pathlib import Path

# pyrefly: ignore [missing-import]
from src.config import GBFS_URL, LOG_DIR, RAW_DATA_DIR


def test_config():
    assert isinstance(RAW_DATA_DIR, Path)
    assert isinstance(LOG_DIR, Path)
    assert isinstance(GBFS_URL, str)
    