import hmac

key = b"device-key"

def sign(data):
    return hmac.new(key, data.encode(), "sha256").hexdigest()

data = "temp=28"
tag = sign(data)

for received in ["temp=28", "temp=80"]:
    print(received, "->", "Accepted" if hmac.compare_digest(sign(received), tag) else "Rejected")
