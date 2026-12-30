packets = [
    ("10.0.0.1", 80),
    ("10.0.0.2", 23),
    ("10.0.0.3", 443),
    ("10.0.0.4", 3389),
]

risky = [23, 3389]

for ip, port in packets:
    print(ip, port, "Intrusion alert" if port in risky else "OK")
