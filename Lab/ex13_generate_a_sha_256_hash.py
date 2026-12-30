import hashlib

text = input("Enter text: ")
print("SHA-256:", hashlib.sha256(text.encode()).hexdigest())
