#!/usr/bin/env bash
# Run the regression tests, then convert a Shopify product CSV to Medusa CSV.

set -euo pipefail

# Git Bash may not inherit PowerShell's Python PATH. Prefer a locally visible
# Python command, then fall back to the Windows launcher.
if command -v python3 >/dev/null 2>&1; then
  python_cmd=(python3)
elif command -v python >/dev/null 2>&1; then
  python_cmd=(python)
elif command -v py.exe >/dev/null 2>&1; then
  python_cmd=(py.exe)
elif command -v py >/dev/null 2>&1; then
  python_cmd=(py)
else
  echo "Error: Python was not found in this Bash environment." >&2
  echo "Run .\\run_converter.ps1 from PowerShell, or add Python to Git Bash PATH." >&2
  exit 1
fi

read -r -p "Shopify input CSV [products_export.csv]: " input_file
input_file="${input_file:-products_export.csv}"

read -r -p "Medusa output CSV [medusa_import.csv]: " output_file
output_file="${output_file:-medusa_import.csv}"

if [[ ! -f "$input_file" ]]; then
  echo "Error: input file not found: $input_file" >&2
  exit 1
fi

echo "Running tests..."
"${python_cmd[@]}" -m unittest discover -s tests -v

echo "Converting $input_file to $output_file..."
"${python_cmd[@]}" shopify_to_medusa.py -i "$input_file" -o "$output_file"

echo "Finished: $output_file"
