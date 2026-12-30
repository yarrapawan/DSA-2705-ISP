from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding

private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public = private.public_key()
pad = padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None)

message = input("Enter message: ").encode()
encrypted = public.encrypt(message, pad)
print("Encrypted:", encrypted.hex()[:60], "...")
print("Decrypted:", private.decrypt(encrypted, pad).decode())
