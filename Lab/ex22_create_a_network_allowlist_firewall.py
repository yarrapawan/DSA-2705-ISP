allowed = ["192.168.1.10", "192.168.1.20"]

ip = input("Enter IP address: ")
print("Allowed" if ip in allowed else "Blocked")
