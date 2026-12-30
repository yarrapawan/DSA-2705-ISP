import random

salaries = [30000, 45000, 50000]
noise = [random.randint(-1000, 1000) for _ in salaries[:-1]]
noise.append(-sum(noise))

masked = [s + n for s, n in zip(salaries, noise)]
print("Masked values:", masked)
print("Total:", sum(masked))
