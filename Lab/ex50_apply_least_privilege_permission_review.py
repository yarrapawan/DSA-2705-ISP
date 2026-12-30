needed = {"read"}
current = {"read", "write", "delete"}

print("Current:", current)
print("Remove:", current - needed)
print("Keep:", current & needed)
