import random

def split(secret):
    a = random.randint(0, 999)
    b = random.randint(0, 999)
    return [a, b, (secret - a - b) % 1000]

shares = [split(10), split(20), split(30)]
partial = [sum(col) % 1000 for col in zip(*shares)]

print("Shares:", shares)
print("Sum of secrets:", sum(partial) % 1000)
