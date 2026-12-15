**Português** · [English](README.en.md)

# Regras e logs do Suricata: alertas, fast.log e eve.json

> **Contexto:** Google Cybersecurity Professional Certificate (curso Sound the Alarm: Detection and Response)
> **Habilidades:** Suricata (IDS), escrita de regras, análise de logs, jq, JSON, linha de comando Linux

## Descrição do projeto

Neste laboratório, eu era analista de segurança e precisava monitorar o tráfego da rede da empresa com o Suricata, um sistema de detecção de intrusão (IDS) de código aberto. Examinei uma regra personalizada, rodei o Suricata contra uma captura de pacotes (`sample.pcap`) e analisei os alertas gerados nos logs `fast.log` e `eve.json`.

Depois do laboratório, escrevi e testei uma regra minha, para praticar a criação de regras.

## A regra do laboratório, parte por parte

```
alert http $HOME_NET any -> $EXTERNAL_NET any (msg:"GET on wire"; flow:established,to_server; content:"GET"; http_method; sid:12345; rev:3;)
```

| Parte | Trecho | O que significa |
|---|---|---|
| Ação | `alert` | Gera um alerta quando o tráfego combina com a regra |
| Protocolo | `http` | Vale só para tráfego HTTP |
| Origem | `$HOME_NET any` | Qualquer porta da rede interna (no laboratório, 172.21.224.0/20) |
| Direção | `->` | Da origem para o destino |
| Destino | `$EXTERNAL_NET any` | Qualquer porta da rede externa |
| Mensagem | `msg:"GET on wire"` | Texto que aparece no alerta |
| Fluxo | `flow:established,to_server` | Só pacotes do cliente para o servidor, em conexão já estabelecida |
| Conteúdo | `content:"GET"; http_method` | Procura `GET` no método HTTP |
| ID e versão | `sid:12345; rev:3` | Identificador único da regra e número da revisão |

Em resumo: a regra alerta sempre que um computador da rede interna faz uma requisição HTTP GET para a internet.

**Outras ações possíveis:** `drop` alerta e descarta o pacote (só no modo IPS); `reject` descarta e manda um reset TCP; `pass` deixa o tráfego passar e pode criar exceções a outras regras.

## Rodando o Suricata

```bash
sudo suricata -r sample.pcap -S custom.rules -k none
```

- `-r sample.pcap`: lê o tráfego de um arquivo de captura, em vez da rede ao vivo.
- `-S custom.rules`: usa só as regras desse arquivo.
- `-k none`: desliga a verificação de checksum, que não é necessária para um pcap de exemplo.

Antes de rodar, a pasta `/var/log/suricata` estava vazia. Depois, apareceram quatro arquivos, entre eles o `fast.log` e o `eve.json`.

![Regra, execução do Suricata e arquivos de log criados](execucao-do-suricata.png)

## fast.log × eve.json

![Conteúdo do fast.log e do eve.json](fast-log-e-eve-json.png)

| | `fast.log` | `eve.json` |
|---|---|---|
| Formato | Uma linha de texto por alerta | JSON, com um evento por linha |
| Conteúdo | Data, regra, prioridade, origem e destino | Tudo isso e mais: `flow_id`, gravidade, dados HTTP (host, URL, User-Agent, status), bytes e pacotes |
| Uso | Checagem rápida, por exemplo para testar uma regra nova | Investigação e envio para um SIEM |

Os dois alertas vieram de 172.21.224.2 para servidores do Google na porta 80. O `eve.json` mostra um detalhe que o `fast.log` não mostra: a requisição foi feita com `curl/7.74.0`, uma ferramenta de linha de comando, e não com um navegador.

## Analisando o eve.json com jq

O `jq` deixa o JSON legível e permite escolher só os campos que interessam:

```bash
jq . /var/log/suricata/eve.json | less
jq -c "[.timestamp,.flow_id,.alert.signature,.proto,.dest_ip]" /var/log/suricata/eve.json
```

![eve.json formatado com jq](eve-json-com-jq.png)

### Um erro que cometi e como corrigi

O enunciado mostrava `jq "select(.flow_id==X)"`, e eu digitei o `X` literalmente. O `jq` respondeu com `X/0 is not defined`, porque `X` era só um marcador para o número do `flow_id`.

![Filtro com jq e o erro com o X](filtro-jq-e-erro-flow-id.png)

O comando certo usa o número de um `flow_id` da saída anterior:

```bash
jq "select(.flow_id==695532272454964)" /var/log/suricata/eve.json
```

Esse filtro mostra todos os eventos da mesma conexão. O `flow_id` serve para juntar tudo o que aconteceu num mesmo fluxo de rede.

## Minha regra: detectar clientes HTTP de linha de comando

Como o tráfego do laboratório vinha do `curl`, escrevi uma regra para alertar quando um computador interno usa `curl` ou `wget` para acessar a internet. Em uma estação de trabalho comum, isso pode indicar um script baixando arquivos ou um malware se comunicando com o servidor de comando e controle.

```
alert http $HOME_NET any -> $EXTERNAL_NET any (msg:"Command-line HTTP client (curl or wget)"; flow:established,to_server; http.user_agent; pcre:"/^(curl|wget)\//i"; classtype:policy-violation; priority:3; sid:1000001; rev:1;)
```

- `http.user_agent` com `pcre`: confere se o User-Agent começa com `curl/` ou `wget/`, sem diferenciar maiúsculas de minúsculas.
- `classtype:policy-violation` e `priority:3`: é uma violação de política de baixa prioridade, não um ataque confirmado.
- `sid:1000001`: usei a faixa de 1000000 a 1999999, reservada para regras locais.

### Teste

Testei a regra no Suricata 7.0.3 com um pcap que eu mesmo gerei com Scapy ([`gera-pcap.py`](teste-regra-propria/gera-pcap.py)). Ele tem três conexões HTTP: uma com `curl`, uma com navegador (`Mozilla/5.0`) e uma com `wget`.

```bash
sudo suricata -r teste.pcap -S command-line-http-client.rules -k none -l log
```

| Origem | User-Agent | `GET on wire` | Minha regra |
|---|---|---|---|
| 172.21.224.2 | `curl/7.74.0` | Alertou | Alertou |
| 172.21.224.5 | `Mozilla/5.0 (Windows NT 10.0; Win64; x64)` | Alertou | Não alertou (correto) |
| 172.21.224.7 | `Wget/1.21.2` | Alertou | Alertou |

O `fast.log` completo do teste está em [`teste-regra-propria/fast.log`](teste-regra-propria/fast.log).

**Limitação:** administradores e scripts legítimos também usam `curl`. Em uma rede real, eu criaria exceções com `pass` para servidores conhecidos, para evitar falsos positivos.

## O que aprendi

- Toda regra do Suricata tem três partes: ação, cabeçalho e opções. Entender cada parte ajuda a ler regras prontas e a escrever as minhas.
- O `fast.log` é bom para conferir rápido se uma regra disparou. O `eve.json` traz o contexto completo para investigar.
- Ler o enunciado com atenção: o `X` era um marcador, não parte do comando. Errar e entender a mensagem de erro também faz parte.
- Toda regra nova precisa ser testada com tráfego que deve alertar e com tráfego que não deve.
