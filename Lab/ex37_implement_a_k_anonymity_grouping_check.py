records = [("20-30", "600"), ("20-30", "600"), ("30-40", "601"), ("30-40", "601"), ("40-50", "602")]
k = 2

groups = {}
for r in records:
    groups[r] = groups.get(r, 0) + 1

for group, size in groups.items():
    print(group, size, "OK" if size >= k else "Not k-anonymous")
