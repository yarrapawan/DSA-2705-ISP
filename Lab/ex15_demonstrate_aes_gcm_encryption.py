import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=128)
aes = AESGCM(key)
nonce = os.urandom(12)

message = input("Enter message: ").encode()
encrypted = aes.encrypt(nonce, message, None)
print("Encrypted:", encrypted.hex())
print("Decrypted:", aes.decrypt(nonce, encrypted, None).decode())
