user_ok = input("User verified (yes/no): ") == "yes"
device_ok = input("Device trusted (yes/no): ") == "yes"
location_ok = input("Location safe (yes/no): ") == "yes"

print("Access allowed" if user_ok and device_ok and location_ok else "Access denied")
