"""SILVER layer: clean the CUSTOMERS table.

Input : warehouse/bronze/customers.parquet
Output: warehouse/silver/customers.parquet
        warehouse/quarantine/customers_rejected.parquet
"""
from typing import Tuple

import pandas as pd

import config
from src.utils.logger import get_logger

logger = get_logger(__name__)


def standardize_country(series: pd.Series) -> pd.Series:
    """Map every country variant to one standard name using config.COUNTRY_MAP."""
    # TODO
    raise NotImplementedError


def standardize_gender(series: pd.Series) -> pd.Series:
    """Return 'Male', 'Female' or 'Unknown'."""
    # TODO
    raise NotImplementedError


def parse_mixed_dates(series: pd.Series) -> pd.Series:
    """Parse dates that arrive in several formats (YYYY-MM-DD and DD/MM/YYYY)."""
    # TODO: careful, pd.to_datetime guesses; be explicit with `format=` per pattern
    raise NotImplementedError


def clean_customers(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Return (clean_df, rejected_df)."""
    # TODO
    raise NotImplementedError


def run() -> None:
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    run()
