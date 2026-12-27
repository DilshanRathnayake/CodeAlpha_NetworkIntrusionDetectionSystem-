import re
import subprocess
import sys

LOG_FILE = "/var/log/suricata/fast.log"
SAFE_IPS = {"127.0.0.1", "10.0.2.15", "10.0.2.2"}
BLOCK_MODE = "--block" in sys.argv

def get_attacker_ips():
    ips = set()
    try:
        with open(LOG_FILE, "r") as f:
            for line in f:
                match = re.search(r"(\d+\.\d+\.\d+\.\d+):\d+ ->|\{\w+\} (\d+\.\d+\.\d+\.\d+):", line)
                if match:
                    ip = match.group(1) or match.group(2)
                    if ip not in SAFE_IPS:
                        ips.add(ip)
    except FileNotFoundError:
        print(f"Log file not found: {LOG_FILE}")
    return ips

def main():
    attacker_ips = get_attacker_ips()
    if not attacker_ips:
        print("No suspicious external IPs found in fast.log.")
        return

    for ip in attacker_ips:
        if BLOCK_MODE:
            print(f"[BLOCKING] Adding iptables DROP rule for {ip}")
            subprocess.run(["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"], check=False)
        else:
            print(f"[DRY-RUN] Would block IP: {ip} (run with --block to enforce)")

if __name__ == "__main__":
    main()
