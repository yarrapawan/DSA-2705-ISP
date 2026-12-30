quiz = [
    ("Should you share your password? (yes/no): ", "no"),
    ("Should you click unknown links? (yes/no): ", "no"),
    ("Should you update your software? (yes/no): ", "yes"),
]

score = 0
for question, answer in quiz:
    if input(question).lower() == answer:
        score += 1

print("Score:", score, "/", len(quiz))
