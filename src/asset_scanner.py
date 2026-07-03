#!/usr/bin/env python3
import socket
import subprocess
import sys
from datetime import datetime

def scan_host(ip, ports):
    """Simple automated asset discovery and port validation script."""
    print(f"[*] Starting vulnerability sweep on target: {ip}")
    print(f"[*] Scan initiated at: {str(datetime.now())}\n")
    
    try:
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1.0)
            result = sock.connect_ex((ip, port))
            if result == 0:
                print(f"[ALERT] Port {port}: OPEN - Potential risk vector detected.")
            else:
                print(f"[OK] Port {port}: Closed.")
            sock.close()
    except KeyboardInterrupt:
        print("\n[!] Scan aborted by administrator.")
        sys.exit()
    except socket.gaierror:
        print("\n[!] Hostname could not be resolved.")
        sys.exit()

if __name__ == "__main__":
    # Target SMB Local Loopback baseline test
    target_ip = "127.0.0.1"
    critical_ports = [21, 22, 23, 80, 443, 445, 3389]
    scan_host(target_ip, critical_ports)
