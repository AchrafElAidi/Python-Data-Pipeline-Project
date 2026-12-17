"""Central configuration. Every path and constant of the project lives here."""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

# --- Raw sources (read-only)
DATASETS_DIR = ROOT_DIR / "datasets"
ORDERS_FILE = DATASETS_DIR / "orders.csv"
CUSTOMERS_FILE = DATASETS_DIR / "customers.json"
PRODUCTS_FILE = DATASETS_DIR / "products.csv"

# --- Warehouse layers (generated)
WAREHOUSE_DIR = ROOT_DIR / "warehouse"
BRONZE_DIR = WAREHOUSE_DIR / "bronze"
SILVER_DIR = WAREHOUSE_DIR / "silver"
QUARANTINE_DIR = WAREHOUSE_DIR / "quarantine"
GOLD_DIR = WAREHOUSE_DIR / "gold"

# --- Logs
LOG_DIR = ROOT_DIR / "logs"
LOG_FILE = LOG_DIR / "pipeline.log"

# --- Business constants
VALID_STATUSES = {"completed", "shipped", "cancelled", "returned", "pending"}
COUNTRY_MAP = {
    # TODO: complete this mapping after exploring the `country` column
    # "ma": "Morocco",
}


def ensure_directories() -> None:
    """Create all output folders if they do not exist."""
    for folder in (BRONZE_DIR, SILVER_DIR, QUARANTINE_DIR, GOLD_DIR, LOG_DIR):
        folder.mkdir(parents=True, exist_ok=True)
