password = input("Enter password: ")

checks = [
    len(password) >= 8,
    any(c.isupper() for c in password),
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() for c in password),
]

score = sum(checks)
print("Strength:", "Strong" if score == 5 else "Medium" if score >= 3 else "Weak")
