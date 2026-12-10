from collections import Counter

LOG_FILE = "Python-Security/Logs/authentication.log"

failed_attempts = Counter()
total_failed = 0

with open(LOG_FILE, "r") as file:
    for line in file:
        if "LOGIN_FAILED" in line:
            total_failed += 1

            user = line.strip().split("user=")[-1]
            failed_attempts[user] += 1

print("\nSECURITY LOG ANALYSIS")
print("---------------------")
print("Total failed login attempts:", total_failed)

for user, count in failed_attempts.items():
    print(f"{user}: {count} failed attempts")

print("\nSUSPICIOUS ACTIVITY")
for user, count in failed_attempts.items():
    if count >= 3:
        print(f"Warning: Repeated failed login attempts for {user}")
