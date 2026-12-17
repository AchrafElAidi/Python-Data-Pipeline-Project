"""GOLD layer: star schema + KPI tables for the analysts.

Input : warehouse/silver/*.parquet
Output: warehouse/gold/*.parquet (+ .csv copies for quick viewing)

Tables
------
dim_customers, dim_products, dim_date, fact_sales
kpi_monthly_revenue, kpi_top_products, kpi_revenue_by_country,
kpi_revenue_by_category, kpi_top_customers, kpi_cancellation_rate
"""
import pandas as pd

import config
from src.utils.logger import get_logger

logger = get_logger(__name__)


def build_dim_customers(customers: pd.DataFrame) -> pd.DataFrame:
    """Add a surrogate key `customer_key` (1..n)."""
    # TODO
    raise NotImplementedError


def build_dim_products(products: pd.DataFrame) -> pd.DataFrame:
    # TODO
    raise NotImplementedError


def build_dim_date(orders: pd.DataFrame) -> pd.DataFrame:
    """One row per calendar day between min and max order date."""
    # TODO: date_key (YYYYMMDD int), year, quarter, month, month_name, day_of_week, is_weekend
    raise NotImplementedError


def build_fact_sales(orders: pd.DataFrame, dim_customers: pd.DataFrame,
                     dim_products: pd.DataFrame) -> pd.DataFrame:
    """Replace business keys by surrogate keys. Keep measures."""
    # TODO
    raise NotImplementedError


def build_kpis(fact: pd.DataFrame, dim_customers: pd.DataFrame, dim_products: pd.DataFrame,
               dim_date: pd.DataFrame) -> dict:
    """Return {'kpi_monthly_revenue': df, ...} (see module docstring)."""
    # TODO: think about which statuses count as revenue
    raise NotImplementedError


def save_table(df: pd.DataFrame, name: str) -> None:
    """Write parquet and csv into config.GOLD_DIR."""
    # TODO
    raise NotImplementedError


def run() -> None:
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    run()
