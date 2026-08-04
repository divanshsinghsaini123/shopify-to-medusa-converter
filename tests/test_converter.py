import unittest

from builders.product_aggregator import ProductAggregator
from mappers.medusa_mapper import MedusaMapper
from models import Product, Variant
from normalizers.shopify_normalizer import ShopifyNormalizer


class ConverterTests(unittest.TestCase):
    def test_variant_images_are_aggregated(self):
        aggregator = ProductAggregator(Product(handle="ring"))
        variant = aggregator.get_or_create_variant("RING-1")
        aggregator.add_variant_image(variant, "https://example.test/ring.jpg")

        product = aggregator.build()

        self.assertEqual(
            product.variants[0].images,
            ["https://example.test/ring.jpg"],
        )
        self.assertEqual(
            product.images,
            ["https://example.test/ring.jpg"],
        )

    def test_mapper_uses_supported_product_image_columns_only(self):
        product = Product(
            handle="ring",
            title="Ring",
            images=["https://example.test/ring.jpg"],
            variants=[Variant(
                sku="RING-1",
                price=999.0,
                images=["https://example.test/ring.jpg"],
            )],
        )

        row = MedusaMapper().convert([product])[0]

        self.assertEqual(row["Product Image 1"], "https://example.test/ring.jpg")
        self.assertNotIn("Product Image 1 Url", row)
        self.assertFalse(any(key.startswith("Variant Image") for key in row))

    def test_duplicate_sku_is_rejected_during_aggregation(self):
        aggregator = ProductAggregator(Product(handle="ring"))
        aggregator.get_or_create_variant("RING-1")

        self.assertIsNone(aggregator.get_or_create_variant("RING-1", 7))
        self.assertEqual(aggregator.duplicate_skus, [("RING-1", 7)])
        self.assertEqual(len(aggregator.product.variants), 1)

    def test_mapper_writes_dynamic_tags_discountable_and_inr_price(self):
        product = Product(
            handle="ring",
            title="Ring",
            tags=["tag1", "tag2", "tag3"],
            discountable=False,
            variants=[Variant(sku="RING-1", price=999.0)],
        )

        row = MedusaMapper(
            currency="INR",
            include_tags=True,
        ).convert([product])[0]

        self.assertEqual(row["Product Tag 1"], "tag1")
        self.assertEqual(row["Product Tag 2"], "tag2")
        self.assertEqual(row["Product Tag 3"], "tag3")
        self.assertEqual(row["Product Discountable"], "FALSE")
        self.assertEqual(row["Variant Price INR"], 999.0)
        self.assertNotIn("Variant Price India [INR]", row)

    def test_mapper_skips_shopify_tag_names_by_default(self):
        product = Product(
            handle="ring",
            title="Ring",
            tags=["pendant"],
            variants=[Variant(sku="RING-1", price=999.0)],
        )

        mapper = MedusaMapper()
        row = mapper.convert([product])[0]

        self.assertNotIn("Product Tag 1", row)
        self.assertEqual(len(mapper.warnings), 1)

    def test_custom_price_column_is_supported(self):
        product = Product(
            handle="ring",
            title="Ring",
            variants=[Variant(sku="RING-1", price=10.0)],
        )

        row = MedusaMapper(
            currency="AUD",
            price_columns={"AUD": "Variant Price AUD"},
        ).convert([product])[0]

        self.assertEqual(row["Variant Price AUD"], 10.0)

    def test_shopify_discountable_column_overrides_default(self):
        rows = [{
            "Handle": "ring",
            "Title": "Ring",
            "Published": "true",
            "Product Discountable": "false",
            "Variant SKU": "RING-1",
            "Variant Price": "999",
        }]

        product = ShopifyNormalizer(default_discountable=True).normalize(rows)[0]

        self.assertFalse(product.discountable)

    def test_option_name_from_sku_empty_row_is_applied_to_variants(self):
        rows = [
            {
                "Handle": "caterpillar",
                "Title": "Caterpillar",
                "Option1 Name": "Color",
                "Option1 Value": "blue",
                "Variant SKU": "",
            },
            {
                "Handle": "caterpillar",
                "Variant SKU": "TENNIS-GREEN",
                "Variant Price": "1999",
                "Option1 Name": "",
                "Option1 Value": "green",
            },
        ]

        product = ShopifyNormalizer().normalize(rows)[0]

        self.assertEqual(product.variants[0].options[0].name, "Color")
        self.assertEqual(product.variants[0].options[0].value, "green")

    def test_duplicate_sku_across_products_is_rejected(self):
        rows = [
            {
                "Handle": "first-product",
                "Title": "First Product",
                "Variant SKU": "SHARED-SKU",
                "Variant Price": "100",
            },
            {
                "Handle": "second-product",
                "Title": "Second Product",
                "Variant SKU": "SHARED-SKU",
                "Variant Price": "200",
            },
        ]

        with self.assertRaisesRegex(
            ValueError,
            "Duplicate variant SKUs detected across the Shopify export",
        ):
            ShopifyNormalizer().normalize(rows)


if __name__ == "__main__":
    unittest.main()
