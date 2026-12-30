import hashlib

names = ["Ravi", "Priya", "Kumar"]

for name in names:
    print(name, "->", "ID-" + hashlib.sha256(name.encode()).hexdigest()[:8])
