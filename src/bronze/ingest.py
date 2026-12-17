"""BRONZE layer: load raw files exactly as they are, add technical metadata.

Rules
-----
- No cleaning, no type conversion (everything stays text).
- Add `_ingested_at` and `_source_file`.
- Output: warehouse/bronze/<table>.parquet
"""
import pandas as pd

import config
from src.utils.logger import get_logger

logger = get_logger(__name__)


def add_metadata(df: pd.DataFrame, source_file: str) -> pd.DataFrame:
    """Add `_ingested_at` (UTC) and `_source_file` columns."""
    # TODO
    raise NotImplementedError


def ingest_orders() -> pd.DataFrame:
    """Read orders.csv as strings and write bronze/orders.parquet."""
    # TODO: pd.read_csv(..., dtype=str, keep_default_na=False)  <- think about why
    raise NotImplementedError


def ingest_customers() -> pd.DataFrame:
    """Read customers.json as strings and write bronze/customers.parquet."""
    # TODO: hint, look at pd.read_json and dtype handling, or json.load + DataFrame
    raise NotImplementedError


def ingest_products() -> pd.DataFrame:
    """Read products.csv as strings and write bronze/products.parquet."""
    # TODO
    raise NotImplementedError


def run() -> None:
    """Run the whole bronze layer."""
    config.ensure_directories()
    # TODO: call the three ingest functions and log row counts
    raise NotImplementedError


if __name__ == "__main__":
    run()
