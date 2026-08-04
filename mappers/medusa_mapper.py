"""
mappers/medusa_mapper.py
------------------------

Converts normalized Product objects into Medusa import rows.
"""

from collections import OrderedDict

from utils.constants import PRICE_COLUMNS


class MedusaMapper:

    def __init__(self, currency="INR", price_columns=None):

        self.currency = currency.upper()
        self.price_columns = dict(PRICE_COLUMNS)
        self.price_columns.update({
            code.upper(): column
            for code, column in (price_columns or {}).items()
        })

        if self.currency not in self.price_columns:
            raise ValueError(
                f"No Medusa price column configured for currency '{self.currency}'."
            )

    # ------------------------------------------------------------

    def convert(self, products):

        rows = []

        for product in products:

            product_images = OrderedDict()

            for index, image in enumerate(product.images, start=1):

                product_images[
                    f"Product Image {index} Url"
                ] = image

            for variant in product.variants:

                row = OrderedDict()

                # --------------------------------------------------
                # Product
                # --------------------------------------------------

                row["Product Id"] = ""

                row["Product Handle"] = product.handle

                row["Product Title"] = product.title

                row["Product Subtitle"] = ""

                row["Product Description"] = product.description

                row["Product Status"] = (
                    "published"
                    if product.published
                    else "draft"
                )

                row["Product Thumbnail"] = (
                    product.thumbnail
                    or (
                        product.images[0]
                        if product.images
                        else ""
                    )
                )

                row["Product Weight"] = ""

                row["Product Length"] = ""

                row["Product Width"] = ""

                row["Product Height"] = ""

                row["Product HS Code"] = ""

                row["Product Origin Country"] = ""

                row["Product MID Code"] = ""

                row["Product Material"] = ""

                row["Shipping Profile Id"] = ""

                row["Product Sales Channel 1"] = ""

                row["Product Collection Id"] = ""

                row["Product Type Id"] = ""

                for index, tag in enumerate(product.tags, start=1):
                    row[f"Product Tag {index}"] = tag

                if not product.tags:
                    row["Product Tag 1"] = ""

                row["Product Discountable"] = (
                    "TRUE" if product.discountable else "FALSE"
                )

                row["Product External Id"] = ""

                # --------------------------------------------------
                # Variant
                # --------------------------------------------------

                row["Variant Id"] = ""

                row["Variant Title"] = variant.title

                row["Variant SKU"] = variant.sku

                row["Variant Barcode"] = variant.barcode

                row["Variant Allow Backorder"] = (
                    "FALSE"
                )

                row["Variant Manage Inventory"] = (
                    "TRUE"
                )

                row["Variant Weight"] = variant.weight

                row["Variant Length"] = ""

                row["Variant Width"] = ""

                row["Variant Height"] = ""

                row["Variant HS Code"] = ""

                row["Variant Origin Country"] = ""

                row["Variant MID Code"] = ""

                row["Variant Material"] = ""

                row[self.price_columns[self.currency]] = (
                    variant.price
                )

                # --------------------------------------------------
                # Options
                # --------------------------------------------------

                for i in range(1, 4):

                    row[
                        f"Variant Option {i} Name"
                    ] = ""

                    row[
                        f"Variant Option {i} Value"
                    ] = ""

                for index, option in enumerate(
                    variant.options,
                    start=1
                ):

                    row[
                        f"Variant Option {index} Name"
                    ] = option.name

                    row[
                        f"Variant Option {index} Value"
                    ] = option.value

                # --------------------------------------------------
                # Product Images
                # --------------------------------------------------

                row.update(product_images)

                # --------------------------------------------------
                # Variant Images
                # --------------------------------------------------

                for index, image in enumerate(
                    variant.images,
                    start=1
                ):

                    row[
                        f"Variant Image {index} Url"
                    ] = image

                rows.append(row)

        return rows
