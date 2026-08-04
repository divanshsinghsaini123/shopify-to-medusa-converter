"""
validators/validator.py
-----------------------

Validates normalized Product objects before mapping/export.
"""

from collections import Counter


class Validator:

    @staticmethod
    def validate(products):

        Validator._validate_handles(products)

        for product in products:

            Validator._validate_product(product)

    # ---------------------------------------------------------

    @staticmethod
    def _validate_handles(products):

        handles = [product.handle for product in products]

        duplicates = [

            handle

            for handle, count in Counter(handles).items()

            if count > 1

        ]

        if duplicates:

            raise ValueError(

                f"Duplicate Product Handles: {duplicates}"

            )

    # ---------------------------------------------------------

    @staticmethod
    def _validate_product(product):

        if not product.handle:

            raise ValueError("Product Handle is required.")

        if not product.title:

            raise ValueError(

                f"{product.handle}: Missing Product Title."

            )

        sku_set = set()

        for variant in product.variants:

            Validator._validate_variant(
                product.handle,
                variant,
                sku_set
            )

    # ---------------------------------------------------------

    @staticmethod
    def _validate_variant(
        handle,
        variant,
        sku_set
    ):

        if not variant.sku:

            raise ValueError(

                f"{handle}: Variant SKU missing."

            )

        if variant.sku in sku_set:

            raise ValueError(

                f"{handle}: Duplicate SKU '{variant.sku}'."

            )

        sku_set.add(variant.sku)

        if variant.price is None:

            raise ValueError(

                f"{handle}: Price missing for SKU '{variant.sku}'."

            )

        if len(variant.options) > 3:

            raise ValueError(

                f"{handle}: More than 3 options for SKU '{variant.sku}'."

            )