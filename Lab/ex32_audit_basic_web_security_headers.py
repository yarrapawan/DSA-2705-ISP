headers = {"Content-Security-Policy": "default-src 'self'", "X-Frame-Options": "DENY"}
required = ["Content-Security-Policy", "X-Frame-Options", "Strict-Transport-Security", "X-Content-Type-Options"]

for h in required:
    print(h, ":", "Present" if h in headers else "Missing")
