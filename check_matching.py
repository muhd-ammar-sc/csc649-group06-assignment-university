
from src.chatbot import find_best, load_dataset

questions = [
    "How do I register for my subjects?",
    "What should I do if I cannot register a course?",
    "How do I sign up for my classes?",
    "How do I drop a course?"
]

rows = load_dataset()

for question in questions:
    print("\nQUESTION:", question)
    for score, row in find_best(question, rows):
        print(round(score, 3), "|", row["Question"])
