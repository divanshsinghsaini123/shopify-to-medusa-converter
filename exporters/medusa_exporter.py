"""
exporters/medusa_exporter.py
----------------------------

Writes Medusa rows into CSV.
"""

from pathlib import Path
import csv


class MedusaExporter:

    def __init__(self, currency="INR"):

        self.currency = currency

    # ---------------------------------------------------------

    def export(
        self,
        rows,
        output_file
    ):

        output_file = Path(output_file)

        if not rows:

            raise ValueError(
                "No rows generated."
            )

        headers = self._build_headers(rows)

        with open(

            output_file,

            "w",

            newline="",

            encoding="utf-8-sig"

        ) as file:

            writer = csv.DictWriter(

                file,

                fieldnames=headers,

                extrasaction="ignore"

            )

            writer.writeheader()

            for row in rows:

                writer.writerow(row)

    # ---------------------------------------------------------

    def _build_headers(
        self,
        rows
    ):

        headers = []

        seen = set()

        for row in rows:

            for column in row.keys():

                if column not in seen:

                    headers.append(column)

                    seen.add(column)

        return headers