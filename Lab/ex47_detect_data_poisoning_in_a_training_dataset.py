import statistics

marks = [50, 52, 49, 51, 48, 500, 50]
middle = statistics.median(marks)

for value in marks:
    if abs(value - middle) > 20:
        print("Suspicious value:", value)
