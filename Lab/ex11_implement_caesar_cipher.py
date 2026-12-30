def caesar(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + key) % 26 + base)
        else:
            result += ch
    return result

text = input("Enter text: ")
key = int(input("Enter key: "))
enc = caesar(text, key)
print("Encrypted:", enc)
print("Decrypted:", caesar(enc, -key))
