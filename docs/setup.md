# Suricata IDS Setup Guide (Kali Linux)

This guide documents the complete setup for **Task 4: Network Intrusion Detection System** using Suricata 8.0.8 on Kali Linux (VirtualBox).

## Environment
- **OS:** Kali Linux (VirtualBox VM)
- **Network Interface:** `eth0`
- **IP Address / Subnet:** `10.0.2.15` (`10.0.2.0/24`)
- **IDS Engine:** Suricata 8.0.8 (IDS Mode)

## 1. Install and Update Suricata
```bash
sudo apt update && sudo apt install -y suricata
sudo suricata-update