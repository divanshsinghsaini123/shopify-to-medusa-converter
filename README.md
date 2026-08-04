# Shopify → Medusa CSV Converter

Convert a Shopify product export CSV into a Medusa v2 product import CSV.

## Project Structure

```
shopify-to-medusa-converter/
│
├── shopify_to_medusa.py        # CLI
│
├── models.py                   # Product, Variant, Option
│
├── readers/
│   ├── __init__.py
│   └── shopify_reader.py
│
├── normalizers/
│   ├── __init__.py
│   └── shopify_normalizer.py
│
├── mappers/
│   ├── __init__.py
│   └── medusa_mapper.py
│
├── exporters/
│   ├── __init__.py
│   └── medusa_exporter.py
│
├── validators/
│   ├── __init__.py
│   └── validator.py
│
├── utils/
│   ├── constants.py
│   ├── helpers.py
│   └── logger.py
│
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+

## Usage

```bash
python shopify_to_medusa.py --input shopify_export.csv --output medusa_import.csv
```

### Options

| Flag | Description |
|------|-------------|
| `-i`, `--input` | Path to Shopify product export CSV (required) |
| `-o`, `--output` | Path for the Medusa import CSV (required) |
| `--currency` | Price currency code (default: `INR`) |
| `--verbose` | Enable debug logging |

### Example

```bash
python shopify_to_medusa.py -i sample/shopify_export.csv -o sample/medusa_import.csv --currency USD --verbose
```

## Pipeline

1. **Reader** — loads raw rows from the Shopify CSV
2. **Normalizer** — groups rows by handle and builds `Product` models
3. **Validator** — checks required fields before export
4. **Mapper** — converts products into Medusa CSV row format
5. **Exporter** — writes the Medusa import file with dynamic image/option columns

## Supported Fields

- Products (title, handle, description, status, thumbnail)
- Variants (SKU, barcode, price, inventory, weight)
- Product options (up to 3)
- Product images (dynamic columns)
- Variant-level inventory and backorder settings

## Author

Divansh Singh
