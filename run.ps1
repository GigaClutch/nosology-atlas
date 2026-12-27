# Nosology Atlas — Windows PowerShell Launcher
$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    Write-Host "Creating Python virtual environment..."
    python -m venv .venv
    .\.venv\Scripts\pip install -e ".[dev]"
}

if (-not (Test-Path "frontend\dist\index.html")) {
    Write-Host "Building frontend bundle..."
    npm --prefix frontend install
    npm --prefix frontend run build
}

Write-Host "Starting Nosology Atlas at http://127.0.0.1:8742/"
.\.venv\Scripts\python -m backend.cli serve
