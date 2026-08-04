"""
utils/logger.py
---------------

Central logging configuration.
"""

import logging
import sys


def setup_logger(verbose: bool = False):

    logger = logging.getLogger("shopify_to_medusa")

    if logger.handlers:
        return logger

    level = logging.DEBUG if verbose else logging.INFO

    logger.setLevel(level)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%H:%M:%S",
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    logger.propagate = False

    return logger