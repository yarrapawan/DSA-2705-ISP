n = 1000
key = 357

def encrypt(x):
    return (x + key) % n

a, b = 15, 25
total = (encrypt(a) + encrypt(b)) % n

print("Encrypted sum:", total)
print("Decrypted sum:", (total - 2 * key) % n)
