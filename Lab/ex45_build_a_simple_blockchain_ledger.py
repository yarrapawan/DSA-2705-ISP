import hashlib

chain = []
previous = "0"

for data in ["A pays B 10", "B pays C 5", "C pays A 2"]:
    block_hash = hashlib.sha256((previous + data).encode()).hexdigest()
    chain.append((data, previous, block_hash))
    previous = block_hash

for data, prev, h in chain:
    print(data, "| prev:", prev[:8], "| hash:", h[:8])
