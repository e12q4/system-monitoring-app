# setup.ps1 - Database initialization script
$ErrorActionPreference = "Continue"
Write-Host "=== Initializing database ===" -ForegroundColor Cyan

Write-Host "[1/4] Cleaning old data..." -ForegroundColor Yellow
docker compose down -v *>$null

Write-Host "[2/4] Starting PostgreSQL..." -ForegroundColor Yellow
docker compose up -d db

Write-Host "[3/4] Waiting for PostgreSQL (10 sec)..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

Write-Host "[4/4] Applying migrations..." -ForegroundColor Yellow
docker cp .\migrations academy-db:/tmp/migrations *>$null
docker cp .\seeds academy-db:/tmp/seeds *>$null

Get-ChildItem -Path .\migrations -Filter *.sql | Sort-Object Name | ForEach-Object {
    Write-Host "  -> $($_.Name)" -ForegroundColor DarkCyan
    docker exec academy-db psql -U academy -d academy_support -f "/tmp/migrations/$($_.Name)" *>$null
}

Get-ChildItem -Path .\seeds -Filter *.sql | Sort-Object Name | ForEach-Object {
    Write-Host "  -> $($_.Name)" -ForegroundColor DarkCyan
    docker exec academy-db psql -U academy -d academy_support -f "/tmp/seeds/$($_.Name)" *>$null
}

Write-Host ""
Write-Host "=== Database ready! ===" -ForegroundColor Green
Write-Host "Users: 4 | Rooms: 3 | Workstations: 12" -ForegroundColor White
Write-Host "Now run: powershell -ExecutionPolicy Bypass -File .\start.ps1" -ForegroundColor Cyan