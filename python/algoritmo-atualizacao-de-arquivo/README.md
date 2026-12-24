**Português** · [English](README.en.md)

# Algoritmo em Python para atualizar uma lista de permissões

> **Contexto:** Google Cybersecurity Professional Certificate (curso Automate Cybersecurity Tasks with Python)
> **Habilidades:** Python, manipulação de arquivos, listas, loops, condicionais, automação de controle de acesso

## Descrição do projeto

Nesta atividade, atuei como analista de segurança em uma organização que controla o acesso a conteúdos restritos pelo endereço IP. Os IPs com permissão ficam no arquivo `allow_list.txt`, a lista de permissões. Recebi também uma lista de remoção (`remove_list`), com os IPs que não devem mais ter acesso.

Criei um algoritmo em Python que abre o arquivo, remove esses IPs e grava a lista atualizada. Fazer isso à mão é lento e fácil de errar. Com o algoritmo, a atualização fica rápida e sempre igual.

O documento preenchido está em [`algoritmo-atualizacao-de-arquivo.pdf`](algoritmo-atualizacao-de-arquivo.pdf), e o código completo está em [`codigo/atualizar_lista.py`](codigo/atualizar_lista.py).

### Visualização

![Página 1](pagina-1.png)

![Página 2](pagina-2.png)

## O algoritmo

```python
import_file = "allow_list.txt"

with open(import_file, "r") as file:
    ip_addresses = file.read()

ip_addresses = ip_addresses.split()

for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)
```

| Etapa | Código | O que faz |
|---|---|---|
| Abrir o arquivo | `with open(import_file, "r") as file:` | Abre a lista para leitura. O `with` fecha o arquivo sozinho no fim do bloco |
| Ler o conteúdo | `file.read()` | Devolve todo o conteúdo do arquivo como uma única string |
| Converter em lista | `ip_addresses.split()` | Separa a string nos espaços e quebras de linha, gerando uma lista de IPs |
| Percorrer a remoção | `for element in remove_list:` | Repete o bloco para cada IP da lista de remoção |
| Remover o IP | `if element in ip_addresses:` e `.remove(element)` | Tira o IP da lista só se ele estiver lá, para evitar erro |
| Gravar o arquivo | `"\n".join(...)` e `file.write(...)` | Junta a lista com um IP por linha e substitui o conteúdo do arquivo |

**Por que o `.remove()` funciona aqui:** ele apaga só a primeira ocorrência do valor. Como a lista não tem IPs duplicados, cada IP removido sai por completo.

## Teste que fiz

Testei o código com um arquivo de exemplo que eu mesmo criei, com 17 IPs, e uma lista de remoção com 4 IPs. Os IPs são de exemplo, não os do laboratório.

| | Quantidade de IPs |
|---|---|
| Antes ([`allow_list-antes.txt`](codigo/allow_list-antes.txt)) | 17 |
| Depois ([`allow_list-depois.txt`](codigo/allow_list-depois.txt)) | 13 |

Os 4 IPs da lista de remoção saíram, e os outros ficaram na mesma ordem.

## O que aprendi

- O `with` é a forma mais segura de abrir arquivos, porque fecha o arquivo mesmo se der erro no meio do bloco.
- O modo `"w"` apaga o conteúdo antigo antes de gravar. Por isso é importante ter a lista completa na memória antes de escrever.
- A condicional antes do `.remove()` evita que o programa pare quando um IP da lista de remoção já não está na lista de permissões.
- No teste, percebi que o `.join()` não coloca uma quebra de linha depois do último IP. Isso não muda o resultado, mas é um detalhe para lembrar se outro programa for ler o arquivo.
