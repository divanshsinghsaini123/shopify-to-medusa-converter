"""
readers/shopify_reader.py

Responsible ONLY for reading Shopify CSV files.

No business logic.
No grouping.
No mapping.
No Medusa knowledge.
"""

from pathlib import Path
import csv


class ShopifyReader:

    def __init__(self, csv_path: Path):

        self.csv_path = Path(csv_path)

    def read(self):
        with self.csv_path.open(
            "r",
            newline="",
            encoding="utf-8-sig",
        ) as file:
            return list(csv.DictReader(file))
