#!/usr/bin/env python3
"""Gera as zonas DNS e o DHCP de produção a partir do plano de endereços.

Os arquivos em servicos/ já estão gerados. Rode este script de novo apenas
se alterar a tabela de hosts abaixo.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZONES = ROOT / "servicos" / "dns" / "zones"
DHCP = ROOT / "servicos" / "dhcp"
DOCS = ROOT / "docs"

# (vlan, ip, nome, setor, funcao)
HOSTS = []


def add_range(vlan, prefix, start, names, setor, funcao):
    for offset, nome in enumerate(names):
        HOSTS.append((vlan, f"{prefix}.{start + offset}", nome, setor, funcao))


def add(vlan, ip, nome, setor, funcao):
    HOSTS.append((vlan, ip, nome, setor, funcao))


# Gateways (interfaces do firewall)
add(10, "10.10.10.1", "gw-dados", "Firewall", "Gateway da VLAN 10")
add(20, "10.10.20.1", "gw-voz", "Firewall", "Gateway da VLAN 20")
add(30, "10.10.30.1", "gw-visitantes", "Firewall", "Gateway da VLAN 30")
add(40, "10.10.40.1", "gw-iot", "Firewall", "Gateway da VLAN 40")
add(50, "10.10.50.1", "gw-servidores", "Firewall", "Gateway da VLAN 50")
add(99, "10.10.99.1", "firewall", "Firewall", "Gerência do firewall")

# VLAN 10 — Dados
add(10, "10.10.10.10", "pc-rec01", "Recepção", "Estação de trabalho")
add_range(10, "10.10.10", 21, [f"pc-mkt{i:02d}" for i in range(1, 11)], "Marketing", "Estação de trabalho")
add(10, "10.10.10.51", "pc-vid01", "Sala de Video Maker", "Estação de edição")
add(10, "10.10.10.52", "pc-vid02", "Sala de Video Maker", "Estação de edição")
add(10, "10.10.10.61", "pc-est01", "Estúdio de Gravação", "Estação de áudio e vídeo")
add(10, "10.10.10.71", "pc-dir01", "Diretoria", "Estação de trabalho")
add(10, "10.10.10.72", "pc-dir02", "Diretoria", "Estação de trabalho")
add(10, "10.10.10.81", "pc-ti01", "TI", "Estação de suporte")
add(10, "10.10.10.82", "pc-ti02", "TI", "Estação de suporte")
add(10, "10.10.10.91", "tv-reuniao", "Sala de Reunião", "Smart TV")

# VLAN 20 — Voz
add(20, "10.10.20.10", "ramal-rec01", "Recepção", "Ramal VoIP")
add_range(20, "10.10.20", 21, [f"ramal-mkt{i:02d}" for i in range(1, 11)], "Marketing", "Ramal VoIP")
add(20, "10.10.20.51", "ramal-vid01", "Sala de Video Maker", "Ramal VoIP")
add(20, "10.10.20.52", "ramal-vid02", "Sala de Video Maker", "Ramal VoIP")
add(20, "10.10.20.61", "ramal-est01", "Estúdio de Gravação", "Ramal VoIP")
add(20, "10.10.20.71", "ramal-dir01", "Diretoria", "Ramal VoIP")
add(20, "10.10.20.72", "ramal-dir02", "Diretoria", "Ramal VoIP")
add(20, "10.10.20.81", "ramal-ti01", "TI", "Ramal VoIP")
add(20, "10.10.20.82", "ramal-ti02", "TI", "Ramal VoIP")

# VLAN 40 — IoT, câmeras e impressoras
add(40, "10.10.40.10", "nvr", "Sala de Equipamentos", "Gravador de vídeo")
add(40, "10.10.40.11", "cam-vid01", "Sala de Video Maker", "Câmera IP")
add(40, "10.10.40.12", "cam-vid02", "Sala de Video Maker", "Câmera IP")
add(40, "10.10.40.13", "cam-est01", "Estúdio de Gravação", "Câmera IP")
add(40, "10.10.40.14", "cam-rec01", "Recepção", "Câmera IP")
add(40, "10.10.40.15", "cam-ti01", "TI", "Câmera IP")
add(40, "10.10.40.16", "cam-eqp01", "Sala de Equipamentos", "Câmera IP")
add(40, "10.10.40.17", "cam-mkt01", "Marketing", "Câmera IP")
add(40, "10.10.40.18", "cam-mkt02", "Marketing", "Câmera IP")
add(40, "10.10.40.19", "cam-reu01", "Sala de Reunião", "Câmera IP")
add(40, "10.10.40.41", "prn-dir01", "Diretoria", "Impressora de rede")
add(40, "10.10.40.42", "prn-mkt01", "Marketing", "Impressora de rede")
add(40, "10.10.40.43", "prn-mkt02", "Marketing", "Impressora de rede")
add(40, "10.10.40.44", "prn-reu01", "Sala de Reunião", "Impressora de rede")
add(40, "10.10.40.45", "prn-vid01", "Sala de Video Maker", "Impressora de rede")
add(40, "10.10.40.46", "prn-rec01", "Recepção", "Impressora de rede")

# VLAN 50 — Servidores
add(50, "10.10.50.5", "servidor", "Sala de Equipamentos", "Servidor Dell PowerEdge T550")
add(50, "10.10.50.10", "dns", "Sala de Equipamentos", "Servidor DNS")
add(50, "10.10.50.11", "dhcp", "Sala de Equipamentos", "Servidor DHCP")
add(50, "10.10.50.20", "intranet", "Sala de Equipamentos", "Servidor web interno")
add(50, "10.10.50.30", "ftp", "Sala de Equipamentos", "Servidor FTP")

# VLAN 99 — Gerência
add(99, "10.10.99.11", "sw-core", "Sala de Equipamentos", "Switch core 52 portas")
add(99, "10.10.99.12", "sw-poe", "Sala de Equipamentos", "Switch PoE 48 portas")
add(99, "10.10.99.21", "ap-mkt", "Marketing", "Access point")
add(99, "10.10.99.22", "ap-rec", "Recepção", "Access point")
add(99, "10.10.99.23", "ap-est", "Estúdio de Gravação", "Access point")
add(99, "10.10.99.24", "ap-ti", "TI", "Access point")

SOA = """$TTL 86400
$ORIGIN {origin}
@ IN SOA dns.nexus.interno. admin.nexus.interno. (
        2026112401 ; serial
        3600       ; refresh
        900        ; retry
        604800     ; expire
        86400 )    ; minimum
  IN NS dns.nexus.interno.
"""


def mac_planejado(ip):
    octetos = [int(x) for x in ip.split(".")]
    return f"02:10:0A:{octetos[2]:02X}:00:{octetos[3]:02X}"


def escrever_zonas():
    ZONES.mkdir(parents=True, exist_ok=True)
    direta = SOA.format(origin="nexus.interno.")
    direta += '  IN TXT "DNS interno da Nexus Marketing."\n'
    direta += "\n; Apelidos dos serviços\n"
    direta += "www     IN A     10.10.50.20\n"
    direta += "portal  IN CNAME intranet.nexus.interno.\n"
    direta += "arquivos IN A    10.10.50.5\n"
    direta += "\n"
    por_zona = {10: [], 20: [], 30: [], 40: [], 50: [], 99: []}
    for vlan, ip, nome, setor, funcao in HOSTS:
        direta += f"{nome:<16} IN A     {ip:<16} ; {setor} — {funcao}\n"
        host = int(ip.split(".")[-1])
        por_zona[vlan].append((host, nome))

    (ZONES / "db.nexus.interno").write_text(direta, encoding="utf-8", newline="\n")

    nomes = {10: "10.10.10.in-addr.arpa.", 20: "20.10.10.in-addr.arpa.",
             30: "30.10.10.in-addr.arpa.", 40: "40.10.10.in-addr.arpa.",
             50: "50.10.10.in-addr.arpa.", 99: "99.10.10.in-addr.arpa."}
    arquivos = {10: "db.10", 20: "db.20", 30: "db.30", 40: "db.40", 50: "db.50", 99: "db.99"}
    for vlan, origin in nomes.items():
        texto = SOA.format(origin=origin)
        for host, nome in sorted(por_zona[vlan]):
            texto += f"{host:<4} IN PTR {nome}.nexus.interno.\n"
        (ZONES / arquivos[vlan]).write_text(texto, encoding="utf-8", newline="\n")


def escrever_dhcp():
    DHCP.mkdir(parents=True, exist_ok=True)
    linhas = [
        "# DHCP de produção da Nexus Marketing & Co.",
        "# Este arquivo NÃO é o que sobe no laboratório Docker.",
        "# Em produção o firewall faz relay (IP helper) para 10.10.50.11.",
        "# O dnsmasq escolhe a faixa pelo endereço do relay (giaddr).",
        "#",
        "# Os MACs 02:10:0A:... são identificadores planejados",
        "# (bit localmente administrado). Na implantação, trocam-se pelos MACs reais.",
        "",
        "port=0",
        "bind-dynamic",
        "except-interface=lo",
        "dhcp-authoritative",
        "log-dhcp",
        "",
        "# VLAN 10 Dados — estações sem reserva caem na faixa dinâmica",
        "dhcp-range=set:dados,10.10.10.100,10.10.10.200,255.255.255.0,8h",
        "dhcp-option=tag:dados,option:router,10.10.10.1",
        "dhcp-option=tag:dados,option:dns-server,10.10.50.10",
        "dhcp-option=tag:dados,option:domain-name,nexus.interno",
        "",
        "# VLAN 20 Voz",
        "dhcp-range=set:voz,10.10.20.100,10.10.20.200,255.255.255.0,12h",
        "dhcp-option=tag:voz,option:router,10.10.20.1",
        "dhcp-option=tag:voz,option:dns-server,10.10.50.10",
        "dhcp-option=tag:voz,option:domain-name,nexus.interno",
        "",
        "# VLAN 30 Visitantes — DNS público, sem domínio interno",
        "dhcp-range=set:guest,10.10.30.50,10.10.30.250,255.255.255.0,4h",
        "dhcp-option=tag:guest,option:router,10.10.30.1",
        "dhcp-option=tag:guest,option:dns-server,1.1.1.1,8.8.8.8",
        "",
        "# Reservas das estações e dos ramais (fora da faixa dinâmica)",
    ]
    for vlan, ip, nome, setor, funcao in HOSTS:
        if vlan not in (10, 20):
            continue
        if nome.startswith("gw-"):
            continue
        linhas.append(
            f"dhcp-host={mac_planejado(ip)},{ip},{nome}  # {setor} — {funcao}"
        )
    linhas.append("")
    (DHCP / "dnsmasq.producao.conf").write_text("\n".join(linhas), encoding="utf-8", newline="\n")


def escrever_tabela():
    DOCS.mkdir(parents=True, exist_ok=True)
    vlan_nome = {
        10: "10 Dados",
        20: "20 Voz",
        30: "30 Visitantes",
        40: "40 IoT",
        50: "50 Servidores",
        99: "99 Gerência",
    }
    linhas = [
        "| VLAN | Endereço IP | Nome | Setor | Função |",
        "| --- | --- | --- | --- | --- |",
    ]
    for vlan, ip, nome, setor, funcao in HOSTS:
        linhas.append(
            f"| {vlan_nome[vlan]} | {ip} | {nome}.nexus.interno | {setor} | {funcao} |"
        )
    (DOCS / "tabela-ips.md").write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    escrever_zonas()
    escrever_dhcp()
    escrever_tabela()
    print(f"hosts={len(HOSTS)}")
