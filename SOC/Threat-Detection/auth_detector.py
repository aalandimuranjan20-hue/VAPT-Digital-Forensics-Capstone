from pathlib import Path
import re
from collections import Counter

log_file = Path("SOC/Threat-Detection/auth-events.log")

if not log_file.exists():
    print("Error: Authentication log file not found.")
    raise SystemExit(1)

data = log_file.read_text(errors="replace")

patterns = {
    "sudo authentication failures": r"sudo:auth.*authentication failure",
    "password-change failures": r"passwd:chauthtok.*authentication failure",
    "screensaver authentication failures": r"xfce4-screensaver:auth.*authentication failure",
}

print("=== AUTHENTICATION THREAT DETECTION ===")

total = 0

for name, pattern in patterns.items():
    count = len(re.findall(pattern, data, re.IGNORECASE))
    total += count
    print(f"{name}: {count}")

print(f"\nTotal authentication failures: {total}")

if total >= 5:
    print("Alert: Review authentication activity.")
else:
    print("Status: Low event count. Continue monitoring.")

print("Note: Event counts alone do not prove an attack.")
