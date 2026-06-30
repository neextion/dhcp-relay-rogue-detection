import time
import os

LOG_DIR = "/mnt/dhcp"
WHITELIST_FILE = "whitelist.txt"

def load_whitelist():
    with open(WHITELIST_FILE) as f:
        return set(line.strip().upper() for line in f)

def get_today_log():
    days =["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    today = days[time.localtime().tm_wday]
    return os.path.join(LOG_DIR, f"DhcpSrvLog-{today}.log")

def parse_dhcp_log(path):
    leases = []
    if not os.path.exists(path):
        return leases
    with open(path, errors="ignore") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) >= 6 and parts[0].strip() == "10":
                ip = parts[4].strip()
                hostname = parts[5].strip()
                mac = parts[6].strip().upper()
                leases.append((ip, mac, hostname))
    return leases

def send_alert(mac, ip, hostname):
    print(f"[ALERT] Rogue device detected! MAC: {mac} IP: {ip} Host: {hostname}")

def monitor():
    whitelist = load_whitelist()
    seen = set()
    print("[*] DHCP Monitor started... watching for rogue devices")
    while True:
        log_path = get_today_log()
        leases = parse_dhcp_log(log_path)
        for ip, mac, hostname in leases:
            key = (ip, mac)
            if key not in seen:
                seen.add(key)
                if mac not in whitelist:
                    send_alert(mac, ip, hostname)
                else:
                    print(f"[OK] Known device — MAC: {mac} IP: {ip} Host: {hostname}")
        time.sleep(15)

if __name__ == "__main__":
    monitor()
