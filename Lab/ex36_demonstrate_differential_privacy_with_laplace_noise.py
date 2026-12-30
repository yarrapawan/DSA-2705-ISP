import random
import math

def laplace(scale):
    u = random.random() - 0.5
    return -scale * math.copysign(1, u) * math.log(1 - 2 * abs(u))

count = 100
epsilon = 0.5
noisy = count + laplace(1 / epsilon)

print("True count:", count)
print("Private count:", round(noisy, 2))
