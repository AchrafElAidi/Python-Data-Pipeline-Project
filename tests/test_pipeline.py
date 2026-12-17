"""Starter tests. Replace the TODOs, then add more. Target: 8+ meaningful tests.

Run with: pytest -v
"""
import pandas as pd
import pytest

# from src.silver.clean_products import clean_price
# from src.silver.clean_customers import standardize_country, standardize_gender


def test_clean_price_removes_dollar_sign():
    # TODO: '$19.99' -> 19.99
    pytest.skip("not implemented yet")


def test_standardize_country_maps_variants():
    # TODO: 'MA', 'maroc', 'Morocco' -> 'Morocco'
    pytest.skip("not implemented yet")


def test_silver_orders_have_no_duplicate_ids():
    # TODO: read warehouse/silver/orders.parquet and assert unique order_id
    pytest.skip("not implemented yet")


def test_row_counts_reconcile():
    # TODO: bronze rows - duplicates removed = silver rows + quarantined rows
    pytest.skip("not implemented yet")


def test_fact_sales_has_no_orphan_keys():
    # TODO: every customer_key / product_key in fact exists in its dimension
    pytest.skip("not implemented yet")

# Ideas for the other tests: no negative quantity in silver, no null keys in gold,
# all dates <= today, status values only in config.VALID_STATUSES, pipeline is idempotent.
