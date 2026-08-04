#!/usr/bin/env python3
"""
===============================================================================
Shopify → Medusa CSV Converter

Author : Divansh Singh
Version: 1.0.0

Description
-----------
Converts a standard Shopify product export CSV into a Medusa product import CSV.
===============================================================================
"""

import argparse
import sys
from pathlib import Path

from readers.shopify_reader import ShopifyReader
from normalizers.shopify_normalizer import ShopifyNormalizer
from mappers.medusa_mapper import MedusaMapper
from exporters.medusa_exporter import MedusaExporter
from validators.validator import Validator
from utils.logger import setup_logger
from models import ConverterStats


# ---------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------

def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Convert Shopify Product Export CSV to Medusa Import CSV"
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Shopify Export CSV"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Output Medusa Import CSV"
    )

    parser.add_argument(
        "--currency",
        default="INR",
        help="Target Currency (Default: INR)"
    )

    parser.add_argument(
        "--price-column",
        action="append",
        default=[],
        metavar="CURRENCY=COLUMN",
        help="Override a Medusa price column, e.g. INR='Variant Price INR'"
    )

    parser.add_argument(
        "--discountable",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Default when Shopify does not supply a Discountable column"
    )

    parser.add_argument(
        "--include-tags",
        action="store_true",
        help="Export tags only when Shopify tag values are existing Medusa tag IDs"
    )

    parser.add_argument(
        "--verbose",
        action="store_true"
    )

    return parser.parse_args()


# ---------------------------------------------------------------------
# Configuration and reporting
# ---------------------------------------------------------------------

def _parse_price_columns(values):
    """Parse repeated CURRENCY=COLUMN overrides from the command line."""
    columns = {}

    for value in values:
        if "=" not in value:
            raise ValueError(
                "Invalid --price-column value. Use CURRENCY=COLUMN."
            )

        currency, column = value.split("=", 1)
        currency = currency.strip().upper()
        column = column.strip()

        if not currency or not column:
            raise ValueError(
                "Invalid --price-column value. Use CURRENCY=COLUMN."
            )

        columns[currency] = column

    return columns


def _log_summary(log, stats):
    log.info(
        "Summary | Products: %d | Variants: %d | Images: %d "
        "(product: %d, variant: %d) | Warnings: %d | Errors: %d",
        stats.products,
        stats.variants,
        stats.product_images + stats.variant_images,
        stats.product_images,
        stats.variant_images,
        stats.warnings,
        stats.errors,
    )


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------

def main():

    args = parse_arguments()

    log = setup_logger(args.verbose)
    stats = ConverterStats()

    input_file = Path(args.input)
    output_file = Path(args.output)

    if not input_file.exists():

        log.error("Input file not found: %s", input_file)
        sys.exit(1)

    try:

        log.info("Reading Shopify CSV...")

        reader = ShopifyReader(input_file)
        df = reader.read()

        log.info("Normalizing products...")

        normalizer = ShopifyNormalizer(
            default_discountable=args.discountable
        )
        products = normalizer.normalize(df)

        log.info("Products Parsed: %d", len(products))

        Validator.validate(products)

        log.info("Mapping to Medusa schema...")

        price_columns = _parse_price_columns(args.price_column)
        mapper = MedusaMapper(
            currency=args.currency,
            price_columns=price_columns or None,
            include_tags=args.include_tags,
        )
        medusa_rows = mapper.convert(products)
        normalizer.warnings.extend(mapper.warnings)

        log.info("Exporting Medusa CSV...")

        exporter = MedusaExporter(currency=args.currency)
        exporter.export(medusa_rows, output_file)

        stats.products = len(products)
        stats.variants = sum(len(product.variants) for product in products)
        stats.product_images = sum(len(product.images) for product in products)
        stats.variant_images = sum(
            len(variant.images)
            for product in products
            for variant in product.variants
        )
        stats.warnings = len(normalizer.warnings)
        _log_summary(log, stats)

        log.info("Done.")
        log.info("Output: %s", output_file)

    except KeyboardInterrupt:

        log.warning("Cancelled by user.")
        sys.exit(0)

    except Exception:

        stats.errors = 1
        _log_summary(log, stats)
        log.exception("Conversion failed.")
        sys.exit(1)


# ---------------------------------------------------------------------

if __name__ == "__main__":
    main()
