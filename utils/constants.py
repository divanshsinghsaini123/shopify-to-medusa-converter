"""
utils/constants.py
------------------

Shared constants used across the converter.
"""

# ==========================================================
# Shopify Columns
# ==========================================================

SHOPIFY = {

    # Product
    "HANDLE": "Handle",
    "TITLE": "Title",
    "DESCRIPTION": "Body (HTML)",
    "VENDOR": "Vendor",
    "CATEGORY": "Product Category",
    "TYPE": "Type",
    "TAGS": "Tags",
    "PUBLISHED": "Published",

    # Options
    "OPTION1_NAME": "Option1 Name",
    "OPTION1_VALUE": "Option1 Value",

    "OPTION2_NAME": "Option2 Name",
    "OPTION2_VALUE": "Option2 Value",

    "OPTION3_NAME": "Option3 Name",
    "OPTION3_VALUE": "Option3 Value",

    # Variant
    "VARIANT_SKU": "Variant SKU",
    "VARIANT_BARCODE": "Variant Barcode",
    "VARIANT_PRICE": "Variant Price",
    "VARIANT_COMPARE_PRICE": "Variant Compare At Price",

    "VARIANT_GRAMS": "Variant Grams",

    "VARIANT_INVENTORY_QTY": "Variant Inventory Qty",
    "VARIANT_INVENTORY_POLICY": "Variant Inventory Policy",

    "VARIANT_IMAGE": "Variant Image",

    "VARIANT_WEIGHT_UNIT": "Variant Weight Unit",

    # Images
    "IMAGE": "Image Src",

    # SEO
    "SEO_TITLE": "SEO Title",
    "SEO_DESCRIPTION": "SEO Description",
}

# ==========================================================
# Medusa Import Columns
# ==========================================================

MEDUSA = {

    # Product
    "PRODUCT_ID": "Product Id",
    "HANDLE": "Product Handle",
    "TITLE": "Product Title",
    "SUBTITLE": "Product Subtitle",
    "DESCRIPTION": "Product Description",
    "STATUS": "Product Status",
    "THUMBNAIL": "Product Thumbnail",

    "WEIGHT": "Product Weight",
    "LENGTH": "Product Length",
    "WIDTH": "Product Width",
    "HEIGHT": "Product Height",

    "HS_CODE": "Product HS Code",
    "ORIGIN_COUNTRY": "Product Origin Country",
    "MID_CODE": "Product MID Code",
    "MATERIAL": "Product Material",

    "SHIPPING_PROFILE": "Shipping Profile Id",

    "SALES_CHANNEL": "Product Sales Channel 1",

    "COLLECTION": "Product Collection Id",

    "TYPE_ID": "Product Type Id",

    "TAG1": "Product Tag 1",

    "DISCOUNTABLE": "Product Discountable",

    "EXTERNAL_ID": "Product External Id",

    # Variant

    "VARIANT_ID": "Variant Id",

    "VARIANT_TITLE": "Variant Title",

    "VARIANT_SKU": "Variant SKU",

    "VARIANT_BARCODE": "Variant Barcode",

    "VARIANT_ALLOW_BACKORDER":
        "Variant Allow Backorder",

    "VARIANT_MANAGE_INVENTORY":
        "Variant Manage Inventory",

    "VARIANT_WEIGHT": "Variant Weight",

    "VARIANT_LENGTH": "Variant Length",

    "VARIANT_WIDTH": "Variant Width",

    "VARIANT_HEIGHT": "Variant Height",

    "VARIANT_HS_CODE": "Variant HS Code",

    "VARIANT_ORIGIN_COUNTRY":
        "Variant Origin Country",

    "VARIANT_MID_CODE":
        "Variant MID Code",

    "VARIANT_MATERIAL":
        "Variant Material",

    "PRICE_USD": "Variant Price USD",

    "PRICE_EUR": "Variant Price EUR",

}

# ==========================================================
# Limits
# ==========================================================

MAX_OPTIONS = 3

DEFAULT_CURRENCY = "INR"

# Medusa price fields use ISO currency codes, not currency display names.
# Add entries here (or pass overrides through the CLI) for any extra
# currencies used by an import.
PRICE_COLUMNS = {
    "USD": "Variant Price USD",
    "EUR": "Variant Price EUR",
    "INR": "Variant Price INR",
}

# ==========================================================
# Boolean Mapping
# ==========================================================

TRUE_VALUES = {
    "TRUE",
    "YES",
    "1",
    "Y"
}

FALSE_VALUES = {
    "FALSE",
    "NO",
    "0",
    "N"
}
