from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

private = Ed25519PrivateKey.generate()
public = private.public_key()

message = input("Enter message: ").encode()
signature = private.sign(message)
received = input("Enter received message: ").encode()

try:
    public.verify(signature, received)
    print("Signature valid")
except InvalidSignature:
    print("Signature invalid")
