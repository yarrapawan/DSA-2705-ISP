logs = [
    ("ravi", "fail"), ("priya", "success"), ("ravi", "fail"),
    ("ravi", "fail"), ("priya", "fail"),
]

count = {}
for user, status in logs:
    if status == "fail":
        count[user] = count.get(user, 0) + 1

for user, fails in count.items():
    print(user, fails, "- Alert" if fails >= 3 else "- Normal")
