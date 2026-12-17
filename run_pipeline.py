"""Single entry point: python run_pipeline.py

Runs Bronze -> Silver -> Gold in the right order and stops loudly on failure.
"""
import time

import config
from src.bronze import ingest
from src.gold import build_gold
from src.silver import clean_customers, clean_orders, clean_products
from src.utils.logger import get_logger

logger = get_logger("pipeline")


def main() -> None:
    config.ensure_directories()
    start = time.time()
    logger.info("=== PIPELINE START ===")

    # TODO: run each step, log its duration, and let exceptions stop the pipeline
    # Order matters: orders need clean customers and products first.
    # ingest.run()
    # clean_products.run()
    # clean_customers.run()
    # clean_orders.run()
    # build_gold.run()

    logger.info("=== PIPELINE END (%.1fs) ===", time.time() - start)


if __name__ == "__main__":
    main()
