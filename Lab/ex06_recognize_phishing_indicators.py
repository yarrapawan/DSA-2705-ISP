message = input("Enter email text: ").lower()
words = ["urgent", "password", "click here", "winner", "verify", "bank"]
found = [w for w in words if w in message]

print("Indicators:", found)
print("Possible phishing" if len(found) >= 2 else "Looks normal")
