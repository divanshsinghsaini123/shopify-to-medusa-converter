<#
Run the regression tests, then convert a Shopify product CSV to Medusa CSV.
Use this helper from PowerShell on Windows.
#>

$inputFile = Read-Host "Shopify input CSV [products_export.csv]"
if ([string]::IsNullOrWhiteSpace($inputFile)) {
    $inputFile = "products_export.csv"
}

$outputFile = Read-Host "Medusa output CSV [medusa_import.csv]"
if ([string]::IsNullOrWhiteSpace($outputFile)) {
    $outputFile = "medusa_import.csv"
}

if (-not (Test-Path -LiteralPath $inputFile -PathType Leaf)) {
    Write-Error "Input file not found: $inputFile"
    exit 1
}

Write-Host "Running tests..."
python -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host "Converting $inputFile to $outputFile..."
python shopify_to_medusa.py -i $inputFile -o $outputFile
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host "Finished: $outputFile"
