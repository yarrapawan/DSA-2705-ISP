roles = {
    "admin": ["read", "write", "delete"],
    "staff": ["read", "write"],
    "student": ["read"],
}

role = input("Enter role: ").lower()
action = input("Enter action: ").lower()

print("Access granted" if action in roles.get(role, []) else "Access denied")
