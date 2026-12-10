
import hashlib
import os
import json

TARGET_FILE = "Python-Security/Test-Files/sample.txt"
HASH_FILE = "Python-Security/Logs/file_hash.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


if not os.path.exists(TARGET_FILE):
    print("Error: Target file not found.")
    raise SystemExit(1)

current_hash = calculate_hash(TARGET_FILE)

if not os.path.exists(HASH_FILE):
    with open(HASH_FILE, "w") as file:
        json.dump({"sha256": current_hash}, file, indent=4)

    print("Baseline hash created successfully.")
    print("SHA-256:", current_hash)

else:
    with open(HASH_FILE, "r") as file:
        saved_data = json.load(file)

    if current_hash == saved_data["sha256"]:
        print("INTEGRITY CHECK: File is unchanged.")
    else:
        print("WARNING: File integrity has changed!")
        print("Previous hash:", saved_data["sha256"])
        print("Current hash:", current_hash)
