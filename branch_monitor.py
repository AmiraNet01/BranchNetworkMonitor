import os
import platform
import time

def ping(host):
    param = '-n' if platform.system().lower()=='windows' else '-c'
    response = os.system(f"ping {param} 1 {host} >nul 2>&1")
    return response == 0

branches = {
    "Branch1": "192.168.1.10",
    "Branch2": "192.168.1.20",
    "Branch3": "192.168.1.30"
}

status = {name: None for name in branches}

while True:
    for name, ip in branches.items():
        is_online = ping(ip)
        if status[name] != is_online:
            status[name] = is_online
            if is_online:
                print(f"[{time.strftime('%H:%M:%S')}] ✅ {name} ({ip}) is Online")
            else:
                print(f"[{time.strftime('%H:%M:%S')}] ❌ [ALERT] {name} ({ip}) is Offline")
    time.sleep(30)