[Português](README.md) · **English**

# Suricata rules and logs: alerts, fast.log and eve.json

> **Context:** Google Cybersecurity Professional Certificate (Sound the Alarm: Detection and Response course)
> **Skills:** Suricata (IDS), rule writing, log analysis, jq, JSON, Linux command line

## Project description

In this lab, I was a security analyst who needed to monitor the company network traffic with Suricata, an open-source intrusion detection system (IDS). I examined a custom rule, ran Suricata against a packet capture (`sample.pcap`) and analyzed the alerts in the `fast.log` and `eve.json` logs.

After the lab, I wrote and tested a rule of my own to practice rule creation.

## The lab rule, part by part

```
alert http $HOME_NET any -> $EXTERNAL_NET any (msg:"GET on wire"; flow:established,to_server; content:"GET"; http_method; sid:12345; rev:3;)
```

| Part | Snippet | What it means |
|---|---|---|
| Action | `alert` | Creates an alert when the traffic matches the rule |
| Protocol | `http` | Only applies to HTTP traffic |
| Source | `$HOME_NET any` | Any port on the internal network (in the lab, 172.21.224.0/20) |
| Direction | `->` | From the source to the destination |
| Destination | `$EXTERNAL_NET any` | Any port on the external network |
| Message | `msg:"GET on wire"` | Text that appears in the alert |
| Flow | `flow:established,to_server` | Only packets from client to server, on an established connection |
| Content | `content:"GET"; http_method` | Looks for `GET` in the HTTP method |
| ID and version | `sid:12345; rev:3` | Unique rule identifier and revision number |

In short: the rule alerts every time a computer on the internal network makes an HTTP GET request to the internet.

**Other possible actions:** `drop` alerts and discards the packet (only in IPS mode); `reject` discards it and sends a TCP reset; `pass` lets the traffic through and can create exceptions to other rules.

## Running Suricata

```bash
sudo suricata -r sample.pcap -S custom.rules -k none
```

- `-r sample.pcap`: reads traffic from a capture file instead of the live network.
- `-S custom.rules`: uses only the rules in this file.
- `-k none`: turns off checksum validation, which is not needed for a sample pcap.

Before running it, the `/var/log/suricata` folder was empty. After, four files appeared, including `fast.log` and `eve.json`.

![Rule, Suricata run and the log files created](execucao-do-suricata.png)

## fast.log vs eve.json

![Contents of fast.log and eve.json](fast-log-e-eve-json.png)

| | `fast.log` | `eve.json` |
|---|---|---|
| Format | One text line per alert | JSON, with one event per line |
| Content | Date, rule, priority, source and destination | All that and more: `flow_id`, severity, HTTP data (host, URL, User-Agent, status), bytes and packets |
| Use | Quick checks, for example to test a new rule | Investigation and sending to a SIEM |

Both alerts came from 172.21.224.2 to Google servers on port 80. The `eve.json` file shows a detail that `fast.log` does not: the request was made with `curl/7.74.0`, a command-line tool, not a browser.

## Analyzing eve.json with jq

`jq` makes the JSON readable and lets me pick only the fields I need:

```bash
jq . /var/log/suricata/eve.json | less
jq -c "[.timestamp,.flow_id,.alert.signature,.proto,.dest_ip]" /var/log/suricata/eve.json
```

![eve.json formatted with jq](eve-json-com-jq.png)

### A mistake I made and how I fixed it

The instructions showed `jq "select(.flow_id==X)"`, and I typed the `X` literally. `jq` answered `X/0 is not defined`, because `X` was only a placeholder for the `flow_id` number.

![jq filter and the error with X](filtro-jq-e-erro-flow-id.png)

The correct command uses a `flow_id` number from the previous output:

```bash
jq "select(.flow_id==695532272454964)" /var/log/suricata/eve.json
```

This filter shows all the events from the same connection. The `flow_id` is used to group everything that happened in the same network flow.

## My rule: detecting command-line HTTP clients

Because the lab traffic came from `curl`, I wrote a rule to alert when an internal computer uses `curl` or `wget` to access the internet. On a normal workstation, this can mean a script downloading files or malware talking to its command and control server.

```
alert http $HOME_NET any -> $EXTERNAL_NET any (msg:"Command-line HTTP client (curl or wget)"; flow:established,to_server; http.user_agent; pcre:"/^(curl|wget)\//i"; classtype:policy-violation; priority:3; sid:1000001; rev:1;)
```

- `http.user_agent` with `pcre`: checks if the User-Agent starts with `curl/` or `wget/`, ignoring upper and lower case.
- `classtype:policy-violation` and `priority:3`: it is a low-priority policy violation, not a confirmed attack.
- `sid:1000001`: I used the 1000000 to 1999999 range, reserved for local rules.

### Test

I tested the rule on Suricata 7.0.3 with a pcap I generated myself with Scapy ([`gera-pcap.py`](teste-regra-propria/gera-pcap.py)). It has three HTTP connections: one with `curl`, one with a browser (`Mozilla/5.0`) and one with `wget`.

```bash
sudo suricata -r teste.pcap -S command-line-http-client.rules -k none -l log
```

| Source | User-Agent | `GET on wire` | My rule |
|---|---|---|---|
| 172.21.224.2 | `curl/7.74.0` | Alerted | Alerted |
| 172.21.224.5 | `Mozilla/5.0 (Windows NT 10.0; Win64; x64)` | Alerted | Did not alert (correct) |
| 172.21.224.7 | `Wget/1.21.2` | Alerted | Alerted |

The full `fast.log` from the test is in [`teste-regra-propria/fast.log`](teste-regra-propria/fast.log).

**Limitation:** administrators and legitimate scripts also use `curl`. On a real network, I would create `pass` exceptions for known servers to avoid false positives.

## What I learned

- Every Suricata rule has three parts: action, header and options. Understanding each part helps me read existing rules and write my own.
- `fast.log` is good for a quick check that a rule fired. `eve.json` brings the full context for an investigation.
- Read the instructions carefully: the `X` was a placeholder, not part of the command. Making a mistake and understanding the error message is part of learning too.
- Every new rule needs to be tested with traffic that should alert and with traffic that should not.
