threats = [
    ("Login", "Spoofing", "Use MFA"),
    ("Database", "Tampering", "Use access control"),
    ("Website", "Denial of service", "Use rate limiting"),
]

print(f"{'Part':<12}{'Threat':<20}{'Solution'}")
for part, threat, fix in threats:
    print(f"{part:<12}{threat:<20}{fix}")
