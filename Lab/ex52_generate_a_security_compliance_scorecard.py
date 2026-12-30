checks = {"Firewall": True, "Antivirus": True, "Backup": False, "MFA": True, "Encryption": False}

for name, done in checks.items():
    print(name, ":", "Yes" if done else "No")

print("Score:", sum(checks.values()) / len(checks) * 100, "%")
