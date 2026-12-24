**Português** · [English](README.en.md)

# Algoritmo em Python para atualizar uma lista de permissões

> **Contexto:** Google Cybersecurity Professional Certificate (curso Automate Cybersecurity Tasks with Python)
> **Habilidades:** Python, abrir e gravar arquivos, listas, loop `for`, condicional `if`

## Descrição do projeto

Nesta atividade, eu trabalho na segurança de uma empresa que só deixa alguns IPs acessarem um conteúdo restrito. Esses IPs ficam no arquivo `allow_list.txt`. Quando um IP perde o acesso, ele precisa sair dessa lista.

Fiz um código em Python que tira esses IPs do arquivo, para não precisar apagar um por um.

Estou adotando a boa prática de escrever o código em inglês, desde o nome das variáveis até as mensagens que aparecem na tela. Também é um jeito de melhorar o meu inglês enquanto estudo.

O documento da atividade está em [`algoritmo-atualizacao-de-arquivo.pdf`](algoritmo-atualizacao-de-arquivo.pdf), e o código está em [`codigo/update_allow_list.py`](codigo/update_allow_list.py).

## O código

![Código completo no VS Code](prints/codigo-completo.png)

| Parte | O que faz |
|---|---|
| `with open(import_file, "r") as file:` | Abre o arquivo só para ler. O `with` fecha o arquivo sozinho no final |
| `file.read()` | Lê tudo e devolve como um texto só |
| `ip_addresses.split()` | Separa o texto e cria uma lista, com um IP em cada posição |
| `for element in remove_list:` | Passa pelos IPs que têm que sair, um de cada vez |
| `if element in ip_addresses:` | Confere se o IP está na lista, para não dar erro |
| `ip_addresses.remove(element)` | Tira o IP da lista |
| `"\n".join(ip_addresses)` | Junta a lista em um texto de novo, com um IP por linha |
| `file.write(ip_addresses)` | Grava a lista nova no arquivo |

O `.remove()` só tira o primeiro valor que encontra. Aqui funciona porque não tem IP repetido na lista.

## Testando

O código foi rodado no VS Code, com Python 3.15.2. Os IPs são de exemplo, não são os do laboratório.

![Saída no terminal](prints/saida-no-terminal.png)

A lista tinha [17 IPs antes](codigo/allow_list-antes.txt) e ficou com [13 depois](codigo/allow_list-depois.txt). Os 4 IPs da `remove_list` saíram.

## O que aprendi

- Texto e lista são coisas diferentes no Python. Para tirar um IP, primeiro precisei transformar o texto em lista com o `.split()`.
- O `"w"` apaga o que estava no arquivo antes de gravar. Se eu errar nessa parte, posso perder a lista, então é bom guardar uma cópia.
- Colocar `print()` entre as partes ajuda a ver o que o código está fazendo.

## Páginas do documento

![Página 1](pagina-1.png)

![Página 2](pagina-2.png)

![Página 3](pagina-3.png)
