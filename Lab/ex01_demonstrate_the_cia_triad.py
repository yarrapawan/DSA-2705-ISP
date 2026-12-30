import hashlib

user = "admin"
data = "Marks: 90"
saved = hashlib.sha256(data.encode()).hexdigest()

print("Confidentiality:", "Allowed" if user == "admin" else "Denied")
new_data = "Marks: 99"
print("Integrity:", "Safe" if hashlib.sha256(new_data.encode()).hexdigest() == saved else "Changed")
up, total = 23, 24
print("Availability:", round(up / total * 100, 2), "%")
