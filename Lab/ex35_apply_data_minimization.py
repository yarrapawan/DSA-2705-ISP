record = {"name": "Ravi", "age": 20, "phone": "9000000000", "religion": "-", "course": "CSE"}
needed = ["name", "course"]

small = {k: record[k] for k in needed}
print("Before:", record)
print("After:", small)
