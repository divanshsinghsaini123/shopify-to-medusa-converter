"""Build one normalized product while Shopify rows are being parsed."""

from collections import OrderedDict

from models import Option, Variant


class ProductAggregator:
    """Collect rows for a product and reject duplicate variant SKUs early."""

    def __init__(self, product):
        self.product = product
        self._variant_index = {}
        self._product_image_index = OrderedDict()
        self._variant_image_indexes = {}
        self._tag_index = OrderedDict()
        self._option_names = {}
        self.warnings = []
        self.duplicate_skus = []

    def get_or_create_variant(self, sku, row_number=None):
        """Return a new variant for ``sku`` or fail on a duplicate SKU.

        Empty SKUs are left for validation because Shopify image-only rows are
        common and do not represent a variant.
        """
        if not sku:
            return None

        if sku in self._variant_index:
            self.duplicate_skus.append((sku, row_number))
            return None

        variant = Variant(sku=sku)
        self._variant_index[sku] = variant
        self._variant_image_indexes[sku] = OrderedDict()
        self.product.variants.append(variant)
        return variant

    def add_product_image(self, image):
        if image:
            self._product_image_index.setdefault(image, None)

    def add_variant_image(self, variant, image):
        if not image:
            return
        image_index = self._variant_image_indexes[variant.sku]
        image_index.setdefault(image, None)
        # Medusa's CSV importer accepts product media only. Keep variant image
        # URLs in the product gallery so they are imported and can be linked to
        # variants later through the Admin or API.
        self.add_product_image(image)

    def add_tags(self, tags):
        for tag in tags:
            if tag:
                self._tag_index.setdefault(tag, None)

    def register_option_name(self, position, name):
        """Remember product-level Shopify option names from every CSV row."""
        if name:
            self._option_names[position] = name

    def add_option(self, variant, name, value, position):
        if not value:
            return

        option_name = name or self._option_names.get(position)
        if not option_name:
            option_name = f"Option {position}"
            warning = (
                f"{self.product.handle}: option {position} has value "
                f"'{value}' but no name; using '{option_name}'."
            )
            if warning not in self.warnings:
                self.warnings.append(warning)

        variant.options.append(Option(name=option_name, value=value))

    def add_metadata(self, key, value):
        if value:
            self.product.metadata[key] = value

    def build(self):
        self.product.images = list(self._product_image_index.keys())
        self.product.tags = list(self._tag_index.keys())

        for variant in self.product.variants:
            variant.images = list(
                self._variant_image_indexes[variant.sku].keys()
            )

        return self.product
