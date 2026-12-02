$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
New-Item -ItemType Directory -Force -Path (Join-Path $root "docs\evidencias") | Out-Null

docker compose up -d --build --wait
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

docker compose exec -T cliente sh -c "sh /opt/validar.sh | tee /tmp/validacao.txt"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

docker cp nexus-cliente:/tmp/validacao.txt (Join-Path $root "docs\evidencias\validacao.txt")
docker compose ps | Out-File -FilePath (Join-Path $root "docs\evidencias\containers.txt") -Encoding utf8
Write-Output "Evidencia salva em docs\evidencias\validacao.txt"
Write-Output "Intranet no navegador: http://localhost:8080"
