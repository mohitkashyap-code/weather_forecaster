# Import libraries
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Directories
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"

# Create directories if they don't exist
def create_dir(path: Path):
    """
    Create a directory if it doesn't exist.
    """
    try:
        path.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        logging.error(f"Permission denied when creating directory {path}")
        raise
    except OSError as e:
        logging.error(f"Error creating directory {path}: {e}")
        raise

# Create necessary directories
create_dir(DATA_DIR)
create_dir(MODELS_DIR)

#Database path
DB_PATH = DATA_DIR / "weather.duckdb"

# Weather Location
CITY = "New Delhi"
LATITUDE = 28.6139
LONGITUDE = 77.2090

# Historical data to fetch (days)
HISTORICAL_DAYS = 365