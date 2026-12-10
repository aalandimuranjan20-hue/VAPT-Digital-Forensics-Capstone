
import json
import sys

config_file = "Cloud-Security/Configuration/sample-cloud-config.json"

if len(sys.argv) > 1:
    config_file = sys.argv[1]

with open(config_file, "r") as file:
    config = json.load(file)

print("CLOUD SECURITY CONFIGURATION SCAN")
print("=" * 40)
print("Configuration:", config_file)

issues = []

if config["storage"]["public_access"]:
    issues.append("HIGH: Cloud storage allows public access.")

if not config["storage"]["encryption_enabled"]:
    issues.append("HIGH: Storage encryption is disabled.")

if config["iam"]["admin_access"]:
    issues.append("MEDIUM: Administrative access is enabled.")

if config["iam"]["wildcard_permissions"]:
    issues.append("HIGH: IAM wildcard permissions are enabled.")

if config["network"]["ssh_access"] == "0.0.0.0/0":
    issues.append("HIGH: SSH access is open to all IP addresses.")

if not config["network"]["firewall_enabled"]:
    issues.append("HIGH: Firewall protection is disabled.")

print("\nScan Results:")

for issue in issues:
    print("[!] " + issue)

print("\nTotal security issues found:", len(issues))

if len(issues) == 0:
    print("No configured security issues detected.")
