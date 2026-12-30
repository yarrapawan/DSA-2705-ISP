import hashlib

def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

with open("sample.txt", "w") as f:
    f.write("Hello")
old = file_hash("sample.txt")

with open("sample.txt", "a") as f:
    f.write(" changed")

print("File is unchanged" if file_hash("sample.txt") == old else "File was modified")
