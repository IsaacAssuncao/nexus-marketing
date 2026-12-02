#!/usr/bin/env python3
"""Envia um DHCPDISCOVER e mostra o DHCPOFFER do dnsmasq."""

import random
import socket
import struct
import sys

TIPOS = {1: "DISCOVER", 2: "OFFER", 3: "REQUEST", 4: "DECLINE", 5: "ACK", 6: "NAK"}


def ip_de(bloco):
    return socket.inet_ntoa(bloco)


def montar_discover(xid, mac):
    pacote = bytearray(236)
    pacote[0] = 1  # BOOTREQUEST
    pacote[1] = 1  # Ethernet
    pacote[2] = 6  # tamanho do MAC
    pacote[4:8] = struct.pack("!I", xid)
    pacote[10:12] = b"\x80\x00"  # pede resposta em broadcast
    pacote[28:34] = mac
    pacote += b"\x63\x82\x53\x63"
    pacote += b"\x35\x01\x01"  # DHCP Discover
    pacote += b"\x3d\x07\x01" + mac  # client identifier
    pacote += b"\x37\x04\x01\x03\x06\x0f"  # mascara, gateway, DNS, dominio
    pacote += b"\xff"
    return bytes(pacote)


def ler_opcoes(dados):
    if dados[236:240] != b"\x63\x82\x53\x63":
        print("Resposta sem o cookie DHCP.")
        return
    indice = 240
    while indice < len(dados):
        codigo = dados[indice]
        if codigo == 255:
            break
        if codigo == 0:
            indice += 1
            continue
        if indice + 1 >= len(dados):
            break
        tamanho = dados[indice + 1]
        valor = dados[indice + 2:indice + 2 + tamanho]
        indice += 2 + tamanho
        if codigo == 53 and valor:
            print(f"Tipo da mensagem: {TIPOS.get(valor[0], valor[0])}")
        elif codigo == 1 and len(valor) == 4:
            print(f"Mascara oferecida: {ip_de(valor)}")
        elif codigo == 3 and len(valor) >= 4:
            print(f"Gateway oferecido: {ip_de(valor[:4])}")
        elif codigo == 6 and len(valor) >= 4:
            enderecos = ", ".join(ip_de(valor[i:i + 4]) for i in range(0, len(valor), 4))
            print(f"DNS oferecido: {enderecos}")
        elif codigo == 15:
            print(f"Dominio oferecido: {valor.decode(errors='replace')}")
        elif codigo == 51 and len(valor) == 4:
            print(f"Tempo de concessao (s): {struct.unpack('!I', valor)[0]}")
        elif codigo == 54 and len(valor) == 4:
            print(f"Identificacao do servidor: {ip_de(valor)}")


def main():
    xid = random.randint(1, 0xFFFFFFFF)
    mac = bytes([0x02, 0x42, 0x0A, 0x0A, 0x32, 0x64])
    soquete = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    soquete.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    soquete.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    soquete.bind(("0.0.0.0", 68))
    soquete.settimeout(8)
    soquete.sendto(montar_discover(xid, mac), ("255.255.255.255", 67))
    print("DHCPDISCOVER enviado para 255.255.255.255:67")
    print(f"xid: {xid}")
    try:
        dados, origem = soquete.recvfrom(2048)
    except socket.timeout:
        print("Nenhum DHCPOFFER chegou em 8 segundos.")
        return 1
    if len(dados) < 240:
        print("Resposta curta demais para ser DHCP.")
        return 1
    xid_resposta = struct.unpack("!I", dados[4:8])[0]
    print(f"Resposta vinda de {origem[0]}:{origem[1]}")
    print(f"xid da resposta: {xid_resposta}")
    print(f"Endereco oferecido (yiaddr): {ip_de(dados[16:20])}")
    print(f"siaddr: {ip_de(dados[20:24])}")
    ler_opcoes(dados)
    if xid_resposta != xid:
        print("O xid da resposta nao confere com o pedido.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
