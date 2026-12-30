devices = {"D101": "sensor", "D102": "camera"}

device_id = input("Enter device ID: ").upper()

if device_id in devices:
    print("Valid device:", devices[device_id])
else:
    print("Unknown device")
