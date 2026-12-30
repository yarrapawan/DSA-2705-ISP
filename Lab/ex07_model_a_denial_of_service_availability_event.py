capacity = 100
traffic = [40, 70, 95, 150, 300, 80]

for minute, requests in enumerate(traffic, 1):
    status = "Available" if requests <= capacity else "Down"
    print("Minute", minute, ":", requests, "requests ->", status)
