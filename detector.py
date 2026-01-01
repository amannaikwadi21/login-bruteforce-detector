import re
import os
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "logs", "sample_auth.log")

THRESHOLD = 3
failed_attempts = defaultdict(int)

with open(LOG_FILE, "r") as file:
    for line in file:
        if "Failed password" in line:
            ip_match = re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", line)
            if ip_match:
                failed_attempts[ip_match.group()] += 1

print("\n🚨 Suspicious IP Report")
print("=====================")

with open("report.txt", "w") as report:
    report.write("Suspicious IP Report\n")
    report.write("=====================\n")

    for ip, count in failed_attempts.items():
        if count >= THRESHOLD:
            line = f"IP: {ip} | Failed Attempts: {count}"
            print(line)              
            report.write(line + "\n") 

print("\n✅ Scan completed. Report saved to report.txt")
