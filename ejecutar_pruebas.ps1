$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    python -m venv .venv
}

.\.venv\Scripts\python -m pip install -r requirements.txt
New-Item -ItemType Directory -Force -Path "reports\screenshots", "logs" | Out-Null

if (-not $env:HEADLESS) {
    $env:HEADLESS = "true"
}

.\.venv\Scripts\python -m pytest @args
exit $LASTEXITCODE
