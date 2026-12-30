likelihood = int(input("Likelihood (1-5): "))
impact = int(input("Impact (1-5): "))
score = likelihood * impact

if score >= 15:
    level = "High"
elif score >= 8:
    level = "Medium"
else:
    level = "Low"

print("Risk score:", score)
print("Risk level:", level)
