low, high = 0, 100

value = float(input("Enter model input: "))
print("Normal input" if low <= value <= high else "Outlier: possible attack")
