$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
docker compose up -d --build --wait
Write-Output "Servicos no ar. Intranet: http://localhost:8080"
