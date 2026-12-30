owner = "ravi"
access = {"ravi": ["read", "write"]}

def grant(by, user, right):
    if by == owner:
        access.setdefault(user, []).append(right)
        print(right, "given to", user)
    else:
        print("Only the owner can give access")

grant("ravi", "priya", "read")
grant("priya", "kumar", "read")
print(access)
