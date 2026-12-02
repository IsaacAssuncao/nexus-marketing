#!/bin/sh
echo "=============================================="
echo " Validacao dos servicos - Nexus Marketing"
echo "=============================================="

echo
echo "[1] Conectividade com o DNS (10.10.50.10)"
ping -c 2 -W 2 10.10.50.10 || true

echo
echo "[2] Resolucao direta de intranet.nexus.interno"
dig +norecurse @10.10.50.10 intranet.nexus.interno A || true

echo
echo "[3] Apelido portal e servico de FTP"
dig +short @10.10.50.10 portal.nexus.interno || true
dig +short @10.10.50.10 ftp.nexus.interno A || true
dig +short @10.10.50.10 dns.nexus.interno A || true

echo
echo "[4] Resolucao reversa"
dig +short @10.10.50.10 -x 10.10.50.20 || true
dig +short @10.10.50.10 -x 10.10.10.21 || true

echo
echo "[5] Resolver configurado no container"
dig +short intranet.nexus.interno A || true

echo
echo "[6] Pagina web por nome"
curl -fsS -D - -o /tmp/intranet.html http://intranet.nexus.interno/ || true
echo
echo "Titulo da pagina:"
grep -o "<title>.*</title>" /tmp/intranet.html || true

echo
echo "[7] Segunda pagina da intranet"
curl -fsS -o /dev/null -w "HTTP %{http_code}\n" http://intranet.nexus.interno/rede.html || true

echo
echo "[8] FTP - listagem"
curl -fsS --user marketing:Nexus2026 ftp://ftp.nexus.interno/campanhas/ || true

echo
echo "[9] FTP - download do briefing"
curl -fsS --user marketing:Nexus2026 ftp://ftp.nexus.interno/campanhas/briefing-campanha.txt || true

echo
echo "[10] DHCP Discover na VLAN de laboratorio"
python3 /opt/dhcp_discover.py || true

echo
echo "Fim da validacao."
