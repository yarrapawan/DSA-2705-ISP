username = input("Enter username: ")

if username.isalnum() and 3 <= len(username) <= 15:
    print("Valid input")
else:
    print("Invalid input")
