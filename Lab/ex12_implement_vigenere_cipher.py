def vigenere(text, key, mode):
    result = ""
    i = 0
    for ch in text.upper():
        if ch.isalpha():
            shift = ord(key[i % len(key)].upper()) - 65
            result += chr((ord(ch) - 65 + mode * shift) % 26 + 65)
            i += 1
        else:
            result += ch
    return result

text = input("Enter text: ")
key = input("Enter key: ")
enc = vigenere(text, key, 1)
print("Encrypted:", enc)
print("Decrypted:", vigenere(enc, key, -1))
