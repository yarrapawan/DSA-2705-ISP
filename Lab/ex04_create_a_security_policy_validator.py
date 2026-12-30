password = input("Enter password: ")
mfa = input("Is MFA enabled (yes/no): ").lower()

if len(password) < 8:
    print("Fail: password too short")
elif mfa != "yes":
    print("Fail: MFA not enabled")
else:
    print("Pass: policy followed")
