levels = {"ransomware": "Critical", "data leak": "High", "phishing": "Medium", "spam": "Low"}

incident = input("Enter incident: ").lower()
print("Severity:", levels.get(incident, "Needs review"))
