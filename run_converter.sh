#!/usr/bin/env bash
# Run the regression tests, then convert a Shopify product CSV to Medusa CSV.

set -euo pipefail

read -r -p "Shopify input CSV [products_export.csv]: " input_file
input_file="${input_file:-products_export.csv}"

read -r -p "Medusa output CSV [medusa_import.csv]: " output_file
output_file="${output_file:-medusa_import.csv}"

if [[ ! -f "$input_file" ]]; then
  echo "Error: input file not found: $input_file" >&2
  exit 1
fi

echo "Running tests..."
python -m unittest discover -s tests -v

echo "Converting $input_file to $output_file..."
python shopify_to_medusa.py -i "$input_file" -o "$output_file"

echo "Finished: $output_file"
