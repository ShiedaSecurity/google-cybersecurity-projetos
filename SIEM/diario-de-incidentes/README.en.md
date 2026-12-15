[Português](README.md) · **English**

# Incident handler's journal: ransomware at a health care clinic

> **Context:** Google Cybersecurity Professional Certificate (Sound the Alarm: Detection and Response course)
> **Skills:** incident documentation, 5 W's, phishing and ransomware analysis

## Project description

In this activity, I wrote the first entry in my incident handler's journal. The scenario is a small U.S. health care clinic that suffered a ransomware attack. Employees could not open files, like medical records, and a ransom note appeared on their computers.

My job was to read the scenario and organize the information using the 5 W's (who, what, when, where and why). I did not use any security tools because the activity was only about documentation.

The completed journal is in [`incident-handlers-journal-en.pdf`](incident-handlers-journal-en.pdf). I will add new entries throughout the course.

## Journal preview

![Journal entry 1](entry-1-en.png)

![Journal entry 2](entry-2-en.png)

![Journal entry 3](entry-3-en.png)

![Journal entry 4](entry-4-en.png)

![Journal entry 5](entry-5-en.png)

![Reflections on the course](reflections-en.png)

## How the attack happened

| Step | What happened |
|---|---|
| 1. Phishing | Several employees received targeted phishing emails with a malicious attachment |
| 2. Malware | The attachment was downloaded and installed malware on the computer |
| 3. Ransomware | With access to the network, the attackers encrypted critical files |
| 4. Ransom | A note demanded a large sum of money in exchange for the decryption key |
| 5. Response | The clinic shut down its systems, reported the incident and asked for technical help |

## Analysis with the 5 W's

| Question | Answer |
|---|---|
| **Who** caused the incident? | An organized group of unethical hackers known for attacking health care and transportation companies. |
| **What** happened? | The attackers sent phishing emails with a malicious attachment and got into the network. Then, they used ransomware to encrypt the clinic's files and demanded a ransom payment. |
| **When** did the incident occur? | On Tuesday morning, at about 9:00 a.m. |
| **Where** did the incident happen? | At a small U.S. health care clinic, on the company's computers and network. |
| **Why** did the incident happen? | The incident happened because the malicious attachment in a phishing email was downloaded, which installed malware and gave the attackers access. The motivation seems to be financial because the ransom note demanded a large sum of money. |

**Additional notes.** Did the clinic have backups to recover the files without paying the ransom, since paying does not guarantee getting the key? I think training employees to recognize phishing would help prevent another attack.

## Entry 2: malicious hash on VirusTotal

In the second entry, I documented the investigation of malware that arrived by email in a password-protected spreadsheet. I used VirusTotal to confirm that the file is malicious and to find other IoCs. The full analysis is in the [Pyramid of Pain with VirusTotal](../piramide-da-dor-virustotal/README.en.md) project.

## Entry 3: phishing alert ticket

In the third entry, I followed the phishing playbook to investigate ticket A-2703 and decided to escalate it to level two because the attachment was malicious. The full analysis is in the [Phishing alert ticket](../tiquete-de-alerta-phishing/README.en.md) project.

## Entry 4: final report review

In the fourth entry, I reviewed the final report of a data breach caused by forced browsing in an e-commerce application. The full analysis is in the [Final report review](../revisao-relatorio-final/README.en.md) project.

## Entry 5: Suricata

In the fifth entry, I documented the use of Suricata, an open-source IDS, to test a rule against a packet capture and analyze the `fast.log` and `eve.json` logs. The full analysis is in the [Suricata rules and logs](../suricata-regras-e-logs/README.en.md) project.

## Final journal review

At the end of the course, I reviewed the whole journal. I rewrote the descriptions to show which phase of the NIST incident response lifecycle each investigation happened in, detailed the use of VirusTotal and Suricata, and answered the three reflection questions about the course.

| Entry | Topic | NIST phase |
|---|---|---|
| 1 | Ransomware at a clinic | Detection and Analysis |
| 2 | Malicious hash on VirusTotal | Detection and Analysis |
| 3 | Phishing alert ticket | Detection and Analysis |
| 4 | Final report review | Post-Incident Activity |
| 5 | Suricata rules and logs | Preparation, Detection and Analysis |

## What I learned

- The 5 W's help turn a confusing story into a short record that is easy to understand.
- A single email attachment can stop an entire company. At a clinic, this also affects the patients.
- It is important to separate what the scenario says from what I think. That is why I left my questions in the additional notes.
