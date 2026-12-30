consent = {"ravi": ["exam", "placement"], "priya": ["exam"]}

user = input("Enter user: ").lower()
purpose = input("Enter purpose: ").lower()

print("Use allowed" if purpose in consent.get(user, []) else "No consent")
