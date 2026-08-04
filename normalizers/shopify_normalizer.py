"""
normalizers/shopify_normalizer.py
---------------------------------

Converts Shopify DataFrame -> List[Product]
"""

from collections import OrderedDict

from builders.product_aggregator import ProductAggregator
from models import Product


class ShopifyNormalizer:

    def __init__(self, default_discountable=True):
        self.default_discountable = default_discountable
        self.warnings = []

    def normalize(self, dataframe):

        aggregators = OrderedDict()
        sku_occurrences = {}
        columns = list(dataframe.columns) if hasattr(dataframe, "columns") else (
            list(dataframe[0].keys()) if dataframe else []
        )
        rows = dataframe.iterrows() if hasattr(dataframe, "iterrows") else enumerate(dataframe)

        for row_number, row in rows:

            handle = self._get(row, "Handle")

            if not handle:
                self.warnings.append(
                    f"Row {row_number + 2}: skipped because Product Handle is empty."
                )
                continue

            if handle not in aggregators:

                product = Product(
                    handle=handle,
                    title=self._get(row, "Title"),
                    description=self._get(row, "Body (HTML)"),
                    vendor=self._get(row, "Vendor"),
                    category=self._get(row, "Product Category"),
                    product_type=self._get(row, "Type"),
                    published=self._bool(row, "Published"),
                    thumbnail=self._get(row, "Image Src"),
                    seo_title=self._get(row, "SEO Title"),
                    seo_description=self._get(row, "SEO Description"),
                    discountable=self._discountable(row),
                )

                aggregators[handle] = ProductAggregator(product)

            aggregator = aggregators[handle]

            # --------------------------------------------------
            # Product Images
            # --------------------------------------------------

            aggregator.add_product_image(
                self._get(row, "Image Src")
            )

            # --------------------------------------------------
            # Tags
            # --------------------------------------------------

            tags = self._get(row, "Tags")

            if tags:

                aggregator.add_tags(
                    [x.strip() for x in tags.split(",")]
                )

            # --------------------------------------------------
            # Variant
            # --------------------------------------------------

            # Shopify can place a product's option name only on an SKU-empty
            # row, while variant rows contain only their option values.
            for i in range(1, 4):
                aggregator.register_option_name(
                    i,
                    self._get(row, f"Option{i} Name"),
                )

            sku = self._get(row, "Variant SKU")

            if sku:
                sku_occurrences.setdefault(sku, []).append(
                    (handle, row_number + 2)
                )

            variant = aggregator.get_or_create_variant(
                sku,
                row_number=row_number + 2,
            )

            if variant:

                variant.title = sku

                variant.barcode = self._get(
                    row,
                    "Variant Barcode"
                )

                variant.inventory_policy = self._get(
                    row,
                    "Variant Inventory Policy"
                )

                variant.inventory_qty = self._int(
                    row,
                    "Variant Inventory Qty"
                )

                variant.price = self._float(
                    row,
                    "Variant Price"
                )

                variant.compare_at_price = self._float(
                    row,
                    "Variant Compare At Price"
                )

                variant.weight = self._float(
                    row,
                    "Variant Grams"
                )

                variant.weight_unit = self._get(
                    row,
                    "Variant Weight Unit"
                )

                # ----------------------------------------------
                # Variant Image
                # ----------------------------------------------

                aggregator.add_variant_image(
                    variant,
                    self._get(row, "Variant Image")
                )

                # ----------------------------------------------
                # Options
                # ----------------------------------------------

                for i in range(1, 4):

                    aggregator.add_option(

                        variant,

                        self._get(
                            row,
                            f"Option{i} Name"
                        ),

                        self._get(
                            row,
                            f"Option{i} Value"
                        ),

                        i,

                    )

            # --------------------------------------------------
            # Shopify Metafields
            # --------------------------------------------------

            for column in columns:

                if column.startswith("product.metafields"):

                    aggregator.add_metadata(
                        column,
                        self._get(row, column)
                    )

        self.warnings.extend(
            warning
            for aggregator in aggregators.values()
            for warning in aggregator.warnings
        )

        duplicates = {
            sku: occurrences
            for sku, occurrences in sku_occurrences.items()
            if len(occurrences) > 1
        }

        if duplicates:
            details = "; ".join(
                f"SKU '{sku}' in " + ", ".join(
                    f"{handle} (CSV row {row_number})"
                    for handle, row_number in occurrences
                )
                for sku, occurrences in duplicates.items()
            )
            raise ValueError(
                "Duplicate variant SKUs detected across the Shopify export. "
                "Each variant must have a unique SKU. "
                + details
            )

        return [

            aggregator.build()

            for aggregator in aggregators.values()

        ]

    # ==========================================================
    # Helpers
    # ==========================================================

    @staticmethod
    def _get(row, column):

        return str(row.get(column, "")).strip()

    @staticmethod
    def _bool(row, column):

        return str(
            row.get(column, "")
        ).strip().upper() == "TRUE"

    def _discountable(self, row):
        """Use an optional Shopify/export column, otherwise use CLI config."""
        for column in ("Product Discountable", "Discountable"):
            if column in row and self._get(row, column):
                return self._bool(row, column)
        return self.default_discountable

    @staticmethod
    def _int(row, column):

        value = str(row.get(column, "")).strip()

        if not value:
            return 0

        return int(float(value))

    @staticmethod
    def _float(row, column):

        value = str(row.get(column, "")).strip()

        if not value:
            return None

        return float(value)
