url = input("Enter URL: ").lower()
print("Secure (HTTPS)" if url.startswith("https://") else "Not secure")
