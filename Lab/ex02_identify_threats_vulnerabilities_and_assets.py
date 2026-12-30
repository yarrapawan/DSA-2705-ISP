assets = [
    ("Database", "Hacker", "Weak password"),
    ("Laptop", "Virus", "No antivirus"),
    ("Website", "DDoS", "No traffic limit"),
]

for asset, threat, weakness in assets:
    print("Asset:", asset, "| Threat:", threat, "| Vulnerability:", weakness)
