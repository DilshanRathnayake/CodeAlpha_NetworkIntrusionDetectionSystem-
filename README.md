# CodeAlpha_NetworkIntrusionDetectionSystem-
Suricata-based Intrusion Detection &amp; Response Lab — Custom Suricata rules (local.rules) and a Python script (respond.py) to detect ICMP/SYN scans and automate IP blocking on Kali Linux.

A hands-on Intrusion Detection and Response lab using **Suricata** on **Kali Linux**. This repository includes custom detection rules and a Python automation script to detect ICMP (`ping`) and TCP SYN (`nmap -sS`) scans and optionally block offending IP addresses.

## Repository Contents

- `local.rules` — Custom Suricata rules to trigger alerts on ICMP traffic and Nmap SYN scans.
- `respond.py` — Python script that parses `/var/log/suricata/fast.log` and reports offending IPs (dry-run by default) or blocks them using the `--block` flag.
- `README.md` — Setup, configuration, and testing instructions.

## Prerequisites

- **Primary VM (IDS):** Kali Linux
- **Secondary VM (Tester/Attacker):** Any VM on the same host-only/NAT network
- `sudo` privileges on both VMs

## Setup & Configuration (Kali Linux)

### 1. Clone the Repository
```bash
git clone https://github.com/DilshanRathnayake/CodeAlpha_NetworkIntrusionDetectionSystem-.git
cd CodeAlpha_NetworkIntrusionDetectionSystem
pwd
