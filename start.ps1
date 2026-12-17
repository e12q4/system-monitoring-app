# start.ps1 - Backend startup script
$ErrorActionPreference = "Continue"
Write-Host "=== Starting Academy Support Backend ===" -ForegroundColor Cyan

if (-not (Test-Path ".\venv\Scripts\python.exe")) {
    Write-Host "Virtual environment not found. Creating..." -ForegroundColor Yellow
    python -m venv venv
    .\venv\Scripts\python.exe -m pip install --upgrade pip *>$null
    .\venv\Scripts\python.exe -m pip install -r requirements.txt *>$null
    Write-Host "Environment created." -ForegroundColor Green
}

Write-Host ""
Write-Host "Server: http://localhost:8000" -ForegroundColor Green
Write-Host "Swagger: http://localhost:8000/docs" -ForegroundColor Green
Write-Host "Stop: Ctrl+C" -ForegroundColor DarkGray
Write-Host ""

.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000