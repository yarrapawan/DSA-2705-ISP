import random

password = input("Enter password: ")

if password == "admin123":
    otp = str(random.randint(1000, 9999))
    print("Your OTP is", otp)
    if input("Enter OTP: ") == otp:
        print("Login successful")
    else:
        print("Wrong OTP")
else:
    print("Wrong password")
