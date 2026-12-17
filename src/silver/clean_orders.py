"""SILVER layer: clean the ORDERS table.  (Run it AFTER products and customers!)

Input : warehouse/bronze/orders.parquet
        warehouse/silver/customers.parquet, warehouse/silver/products.parquet (for integrity checks)
Output: warehouse/silver/orders.parquet
        warehouse/quarantine/orders_rejected.parquet
"""
from typing import Tuple

import pandas as pd

import config
from src.utils.logger import get_logger

logger = get_logger(__name__)


def flag_rejects(df: pd.DataFrame, customers: pd.DataFrame, products: pd.DataFrame) -> pd.DataFrame:
    """Add a `reject_reason` column (empty string if the row is valid).

    Rules to check: invalid/future date, quantity <= 0 or missing, price <= 0,
    unknown customer_id, unknown product_id, invalid status.
    Tip: build one boolean mask per rule, then combine the reasons.
    """
    # TODO
    raise NotImplementedError


def clean_orders(
    df: pd.DataFrame, customers: pd.DataFrame, products: pd.DataFrame
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Return (clean_df, rejected_df). clean_df must contain `total_amount`."""
    # TODO:
    # 1. drop duplicate order_id
    # 2. convert types (dates, ints, floats)
    # 3. standardize status
    # 4. flag_rejects -> split into clean / rejected
    # 5. add total_amount
    raise NotImplementedError


def run() -> None:
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    run()
