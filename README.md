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

### Configuration

- `--discountable` / `--no-discountable` sets the default product
  discountability when the Shopify export has no `Product Discountable` or
  `Discountable` column.
- `--price-column CURRENCY=COLUMN` overrides a Medusa price-column name. For
  example: `--price-column "AUD=Variant Price AUD"`.

The built-in mapping includes `USD → Variant Price USD`,
`EUR → Variant Price EUR`, and `INR → Variant Price INR`.

By default, Shopify tag names are skipped. Medusa's CSV importer expects
`Product Tag *` values to be existing Medusa tag IDs, not tag names. Use
`--include-tags` only if your input values are already valid Medusa tag IDs.

## Tests

Run the regression suite with the Python standard library:

```bash
python -m unittest discover -s tests -v
```

The suite verifies variant-image aggregation, parse-time duplicate SKU
rejection, dynamic product-tag columns, Shopify/configured discountability,
and default/custom Medusa price-column mappings.

### Interactive conversion helper

On Git Bash, WSL, or another Bash shell, run:

```bash
bash run_converter.sh
```

It asks for the input and output CSV paths, runs the tests, then performs the
conversion only if the tests pass. Press Enter to use
`products_export.csv` and `medusa_import.csv` as the defaults.

On Windows PowerShell, use the native helper instead:

```powershell
.\run_converter.ps1
```

If PowerShell's execution policy blocks it, run it for the current session:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\run_converter.ps1
```

### Images

Medusa's CSV importer supports `Product Image 1`, `Product Image 2`, and so
on. It does not support `Variant Image` CSV columns. Shopify variant-image
URLs are therefore included in the product's imported media gallery. If you
need to associate those images with individual Medusa variants, do that after
import through Medusa Admin or the API.

Shopify may write an option's name only on an SKU-empty product row and put
the values on later variant rows. The converter carries those names forward,
so Medusa receives a valid option name and value for every variant.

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
divanshsinghsaini123@gmail.com




