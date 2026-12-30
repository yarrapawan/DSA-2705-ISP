phone = input("Enter phone number: ")
email = input("Enter email: ")

user, domain = email.split("@")
print("Phone:", "*" * (len(phone) - 4) + phone[-4:])
print("Email:", user[0] + "***@" + domain)
