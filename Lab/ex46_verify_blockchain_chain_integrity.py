import hashlib

def make_hash(prev, data):
    return hashlib.sha256((prev + data).encode()).hexdigest()

chain = []
prev = "0"
for data in ["block1", "block2", "block3"]:
    chain.append([data, prev, make_hash(prev, data)])
    prev = chain[-1][2]

def valid():
    prev = "0"
    for data, p, h in chain:
        if p != prev or make_hash(p, data) != h:
            return False
        prev = h
    return True

print("Before change:", valid())
chain[1][0] = "fake"
print("After change:", valid())
