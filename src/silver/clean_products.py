"""SILVER layer: clean the PRODUCTS table.

Input : warehouse/bronze/products.parquet
Output: warehouse/silver/products.parquet
        warehouse/quarantine/products_rejected.parquet  (with `reject_reason`)
"""
from typing import Tuple

import pandas as pd

import config
from src.utils.logger import get_logger

logger = get_logger(__name__)


def clean_price(series: pd.Series) -> pd.Series:
    """Convert strings like '$19.99' or '19.99' to float. Invalid -> NaN."""
    # TODO
    raise NotImplementedError


def clean_products(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Return (clean_df, rejected_df). Rejected rows must have `reject_reason`."""
    # TODO:
    # 1. trim + standardize text (name, category)
    # 2. clean price
    # 3. drop duplicate product_id
    # 4. reject rows with missing price or category
    raise NotImplementedError


def run() -> None:
    # TODO: read bronze, call clean_products, save both outputs, log counts
    raise NotImplementedError


if __name__ == "__main__":
    run()
