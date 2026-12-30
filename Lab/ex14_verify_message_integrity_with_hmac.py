import hmac

key = b"secret"
message = input("Enter message: ").encode()
tag = hmac.new(key, message, "sha256").hexdigest()

received = input("Enter received message: ").encode()
new_tag = hmac.new(key, received, "sha256").hexdigest()

print("Message is authentic" if hmac.compare_digest(tag, new_tag) else "Message was changed")
