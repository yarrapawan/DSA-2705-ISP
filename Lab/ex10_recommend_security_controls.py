controls = {
    "virus": "Install antivirus",
    "phishing": "Train users",
    "weak password": "Use strong passwords and MFA",
    "data loss": "Take regular backups",
}

threat = input("Enter threat: ").lower()
print("Control:", controls.get(threat, "Do a risk review"))
