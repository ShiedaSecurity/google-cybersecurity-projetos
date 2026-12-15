**Português** · [English](README.en.md)

# Diário de incidentes: ransomware em uma clínica de saúde

> **Contexto:** Google Cybersecurity Professional Certificate (curso Sound the Alarm: Detection and Response)
> **Habilidades:** documentação de incidentes, 5 W's, análise de phishing e ransomware

## Descrição do projeto

Nesta atividade, fiz o primeiro registro do meu diário de incidentes. O cenário é uma pequena clínica de saúde dos EUA que sofreu um ataque de ransomware. Os funcionários não conseguiam abrir arquivos, como os registros médicos, e uma nota de resgate apareceu nos computadores.

Meu trabalho foi ler o cenário e organizar as informações usando os 5 W's (quem, o que, quando, onde e por que). Não usei nenhuma ferramenta de segurança, porque a atividade era só de documentação.

O diário preenchido está em [`diario-de-incidentes.pdf`](diario-de-incidentes.pdf). Vou acrescentar novos registros ao longo do curso.

## Visualização do diário

![Registro 1 do diário](registro-1.png)

![Registro 2 do diário](registro-2.png)

![Registro 3 do diário](registro-3.png)

![Registro 4 do diário](registro-4.png)

![Registro 5 do diário](registro-5.png)

![Reflexões sobre o curso](reflexoes.png)

## Como o ataque aconteceu

| Etapa | O que aconteceu |
|---|---|
| 1. Phishing | Vários funcionários receberam e-mails de phishing direcionados, com um anexo malicioso |
| 2. Malware | O anexo foi baixado e instalou malware no computador |
| 3. Ransomware | Com acesso à rede, os invasores criptografaram os arquivos essenciais |
| 4. Resgate | Uma nota pedia uma grande soma de dinheiro em troca da chave de descriptografia |
| 5. Resposta | A clínica desligou os sistemas, relatou o incidente e pediu ajuda técnica |

## Análise com os 5 W's

| Pergunta | Resposta |
|---|---|
| **Quem** causou o incidente? | Um grupo organizado de hackers antiéticos, conhecido por atacar empresas de saúde e de transporte. |
| **O que** aconteceu? | Os invasores enviaram e-mails de phishing com um anexo malicioso e conseguiram entrar na rede. Depois, usaram um ransomware para criptografar os arquivos da clínica e pediram um resgate em dinheiro. |
| **Quando** ocorreu o incidente? | Na terça-feira de manhã, por volta das 9h00. |
| **Onde** ocorreu o incidente? | Em uma pequena clínica de saúde dos EUA, nos computadores e na rede da empresa. |
| **Por que** ocorreu o incidente? | O incidente ocorreu porque o anexo malicioso de um e-mail de phishing foi baixado, o que instalou malware e deu acesso aos invasores. A motivação parece ser financeira, porque a nota de resgate pedia uma grande soma de dinheiro. |

**Notas adicionais.** Será que a clínica tinha backups para recuperar os arquivos sem pagar o resgate, já que pagar não garante receber a chave? Acho que treinar os funcionários para reconhecer phishing ajudaria a evitar outro ataque.

## Registro 2: hash malicioso no VirusTotal

No segundo registro, documentei a investigação de um malware que chegou por e-mail em uma planilha protegida por senha. Usei o VirusTotal para confirmar que o arquivo é malicioso e encontrar outros IoCs. A análise completa está no projeto [Pirâmide da Dor com VirusTotal](../piramide-da-dor-virustotal/).

## Registro 3: tíquete de alerta de phishing

No terceiro registro, segui o playbook de phishing para investigar o tíquete A-2703 e decidi encaminhá-lo ao nível 2, porque o anexo era malicioso. A análise completa está no projeto [Tíquete de alerta de phishing](../tiquete-de-alerta-phishing/).

## Registro 4: revisão do relatório final

No quarto registro, revisei o relatório final de uma violação de dados causada por navegação forçada em um aplicativo de e-commerce. A análise completa está no projeto [Revisão do relatório final](../revisao-relatorio-final/).

## Registro 5: Suricata

No quinto registro, documentei o uso do Suricata, um IDS de código aberto, para testar uma regra contra uma captura de pacotes e analisar os logs `fast.log` e `eve.json`. A análise completa está no projeto [Regras e logs do Suricata](../suricata-regras-e-logs/).

## Revisão final do diário

No fim do curso, revisei o diário inteiro. Reescrevi as descrições para indicar em qual fase do ciclo de vida de resposta a incidentes da NIST cada investigação aconteceu, detalhei o uso do VirusTotal e do Suricata e respondi às três perguntas de reflexão sobre o curso.

| Registro | Tema | Fase da NIST |
|---|---|---|
| 1 | Ransomware em uma clínica | Detecção e Análise |
| 2 | Hash malicioso no VirusTotal | Detecção e Análise |
| 3 | Tíquete de alerta de phishing | Detecção e Análise |
| 4 | Revisão do relatório final | Atividade Pós-Incidente |
| 5 | Regras e logs do Suricata | Preparação, Detecção e Análise |

## O que aprendi

- Os 5 W's ajudam a transformar uma história confusa em um registro curto e fácil de entender.
- Um único anexo de e-mail pode parar uma empresa inteira. Em uma clínica, isso afeta também os pacientes.
- É importante separar o que o cenário diz do que eu acho. Por isso, deixei minhas dúvidas nas notas adicionais.
