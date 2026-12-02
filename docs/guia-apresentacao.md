# Como apresentar a AED

A apresentação é uma conversa de 10 a 12 minutos com o professor. Todos falam. Uma pessoa fica no computador.

Não existe um PowerPoint à parte. A parte visual são as figuras do PDF `docs/AED-Nexus-Marketing.pdf`. A parte prática é o site e quatro comandos, na mesma apresentação, logo depois das figuras.

Ordem:

1. Empresa
2. Figura 1, a rede física
3. Figura 2, as VLANs e os IPs
4. Demonstração ao vivo
5. Decisões, em uma frase cada

## Antes de entrar na sala

Abra o Docker Desktop e espere ele ficar em execução. Abra o PDF na Figura 1. Abra o navegador em http://localhost:8080. Abra o PowerShell nesta pasta:

```powershell
cd "C:\Users\Tatiane\OneDrive\Desktop\AED Redes de Computadores"
docker compose up -d --wait
```

Espere os containers ficarem prontos. Aumente a letra do navegador e do PowerShell.

No dia anterior, rode uma vez o script abaixo. Ele constrói as imagens e demora. Não use esse script na frente do professor.

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\subir.ps1
```

## 1. Empresa — cerca de 1 minuto

Quem fala: Adryan.

O que dizer: a Nexus Marketing é uma agência em Goiânia. São 18 pessoas, entre recepção, marketing, vídeo, estúdio, diretoria e TI. O dia a dia é arquivo grande, reunião online e visita de cliente. Por isso a rede separa o computador do funcionário, o telefone, a câmera e o Wi-Fi de quem está só de passagem.

## 2. Rede física — cerca de 2 minutos

Quem fala: Arthur. Mostre a Figura 1 do PDF.

O que dizer: a fibra da Vivo chega no firewall. O firewall liga no switch principal. Esse switch liga em outro, com PoE, por dois cabos juntos. Cada computador, telefone e câmera sai de um desses switches. Se um cabo de mesa arrebenta, só aquela mesa fica sem rede. O cabo é Cat6, a 1 Gbps. A câmera recebe energia pelo próprio cabo de rede.

## 3. VLANs e endereços — cerca de 3 minutos

Quem fala: Isaac. Mostre a Figura 2 do PDF.

O que dizer: a empresa usa o bloco `10.10.0.0/16`, dividido em seis redes. O terceiro número do IP é o número da VLAN.

| VLAN | Rede | Quem usa |
| --- | --- | --- |
| 10 | 10.10.10.0/24 | Computadores da equipe |
| 20 | 10.10.20.0/24 | Telefones |
| 30 | 10.10.30.0/24 | Wi-Fi de visitantes |
| 40 | 10.10.40.0/24 | Câmeras e impressoras |
| 50 | 10.10.50.0/24 | DNS, DHCP, intranet e FTP |
| 99 | 10.10.99.0/24 | Firewall, switches e access points |

O exemplo para memorizar é o computador de Marketing 01: IP `10.10.10.21`, máscara `255.255.255.0`, gateway `10.10.10.1`, DNS `10.10.50.10`. O visitante fica na VLAN 30 e não entra na rede interna.

## 4. Demonstração — cerca de 4 minutos

Quem fala: Kauan, com o computador já preparado.

Passe do PDF para o navegador e para o PowerShell. Digite um comando, aperte Enter, espere a resposta e só então digite o próximo. No `dig`, o endereço fica entre aspas. Sem as aspas o PowerShell não executa o comando.

### Intranet

Abra http://localhost:8080 e clique em **Como acessar a rede**.

O que é: a página interna da agência. O serviço está no IP `10.10.50.20`. No notebook da apresentação o Windows chega nela pela porta 8080. Na empresa, o funcionário abre o nome `intranet.nexus.interno`.

### DNS — o nome vira um IP

```powershell
docker compose exec cliente dig +short "@10.10.50.10" intranet.nexus.interno A
```

Deve aparecer `10.10.50.20`.

O que é: o servidor DNS, em `10.10.50.10`, traduz o nome do site para o endereço dele.

### DNS — o IP vira um nome

```powershell
docker compose exec cliente dig +short "@10.10.50.10" -x 10.10.10.21
```

Deve aparecer `pc-mkt01.nexus.interno.`

O que é: o mesmo DNS sabe que `10.10.10.21` é o computador 1 do marketing.

### FTP — o arquivo da campanha

```powershell
docker compose exec cliente curl -fsS --user marketing:Nexus2026 ftp://ftp.nexus.interno/campanhas/briefing-campanha.txt
```

Deve aparecer o texto do briefing. Usuário `marketing`, senha `Nexus2026`.

O que é: o marketing guarda e busca os arquivos pesados no FTP `10.10.50.30`.

### DHCP — o endereço automático

```powershell
docker compose exec cliente python3 /opt/dhcp_discover.py
```

Aponte na tela: `OFFER`, o endereço `10.10.50.163`, máscara `255.255.255.0`, gateway `10.10.50.1`, DNS `10.10.50.10` e domínio `nexus.interno`.

O que é: o DHCP em `10.10.50.11` oferece sozinho esses dados. O gateway desta tela é `10.10.50.1` porque o teste está na VLAN 50. O gateway do computador de Marketing continua sendo `10.10.10.1`. A faixa dos computadores, dos telefones e dos visitantes está no arquivo `servicos/dhcp/dnsmasq.producao.conf`. Na empresa, o firewall encaminha o pedido de cada VLAN até esse servidor.

## 5. Decisões — cerca de 1 minuto

Quem fala: Murillo.

Diga só isto:

- O trabalho de Redes I descrevia as VLANs de dois jeitos. Aqui ficou uma lista só, com uma rede a mais para os servidores.
- O acesso é 1 Gbps. Cat6 no lance da mesa não sustenta 10 Gbps.
- O Docker prova os quatro serviços. Ele não configura switch, cabo nem PoE. Isso continua no projeto físico.

## Se o professor perguntar

**Por que o teste está na rede dos servidores?** Porque o Docker deste laboratório tem uma rede só, a VLAN 50. Quem liga uma VLAN na outra, na empresa, é o firewall.

**O DHCP deu IP para o marketing?** Não. Ele ofereceu um endereço da VLAN 50. O marketing, na empresa, está na faixa `10.10.10.100` a `10.10.10.200`.

**E se o DNS cair?** O site e o FTP continuam no IP, mas o nome deixa de abrir.

**O visitante vê a intranet?** Não. A VLAN 30 só sai para a internet.

## Se um comando falhar

| O que aconteceu | O que fazer |
| --- | --- |
| O `docker` não responde | Abra o Docker Desktop, espere iniciar e rode `docker compose up -d --wait` |
| A página não abre | Rode `docker compose ps`. Os cinco containers precisam estar Up |
| O `dig` volta vazio | `docker compose restart dns`, espere 10 segundos e repita |
| O FTP falha | `docker compose up -d --no-deps --force-recreate ftp` e repita o `curl` |
| O DHCP não responde | `docker compose restart dhcp` e repita o Python |

Se não voltar a tempo, diga que a saída completa já está na seção 9 do PDF e siga para as decisões. Não reconstrua as imagens na frente da turma.
