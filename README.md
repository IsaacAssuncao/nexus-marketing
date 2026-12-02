# Nexus Marketing

Infraestrutura e serviços de rede da Nexus Digital Solutions Ltda.

O relatório está em [docs/projeto.html](docs/projeto.html). O PDF para entrega está em [docs/AED-Nexus-Marketing.pdf](docs/AED-Nexus-Marketing.pdf). Os diagramas estão em `diagramas/`. Os serviços sobem com Docker Compose.

## O que está implementado

| Serviço | Nome | IP | Onde |
| --- | --- | --- | --- |
| DNS (BIND) | dns.nexus.interno | 10.10.50.10 | `servicos/dns` |
| DHCP (dnsmasq) | dhcp.nexus.interno | 10.10.50.11 | `servicos/dhcp` |
| Intranet (Nginx) | intranet.nexus.interno | 10.10.50.20 | `servicos/web` |
| FTP (vsftpd) | ftp.nexus.interno | 10.10.50.30 | `servicos/ftp` |
| Estação de teste | — | 10.10.50.100 | `servicos/cliente` |

A rede do laboratório é a VLAN de servidores, `10.10.50.0/24`. O plano completo das seis VLANs está no relatório.

## Como executar

É preciso o Docker Desktop aberto e em execução.

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\subir.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\validar.ps1
```

- Intranet no navegador do Windows: http://localhost:8080
- Dentro do laboratório, o nome é http://intranet.nexus.interno
- FTP do laboratório: usuário `marketing`, senha `Nexus2026`
- Para encerrar: `powershell -ExecutionPolicy Bypass -File .\scripts\parar.ps1`

A validação grava a saída em `docs/evidencias/validacao.txt`.

## Documentos do projeto

- `docs/projeto.html` — documento do trabalho. No navegador, Ctrl+P gera o PDF.
- `diagramas/topologia-fisica.svg` e `diagramas/topologia-logica.svg`
- `servicos/dhcp/dnsmasq.producao.conf` — DHCP das VLANs reais
- `servicos/dhcp/dnsmasq.lab.conf` — DHCP que de fato roda no Docker
- `servicos/dns/zones/` — zonas direta e reversas

Os arquivos de zona e o DHCP de produção são gerados por `scripts/gerar_plano.py`. Eles já estão prontos. Só rode o script de novo se mudar um endereço.
