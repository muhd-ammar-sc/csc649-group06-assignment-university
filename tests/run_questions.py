# Asks the chatbot every test question and saves a validation report
# to docs/validation-results.md. Fill in the Accurate and Relevant columns yourself.
# Run from the main folder with: python tests/run_questions.py

import csv
import sys
from datetime import date
from pathlib import Path

MAIN_FOLDER = Path(__file__).parent.parent
sys.path.insert(0, str(MAIN_FOLDER))

from src.chatbot import get_answer

with open(MAIN_FOLDER / "tests" / "test_questions.csv", newline="", encoding="utf-8") as f:
    questions = list(csv.DictReader(f))

lines = []
lines.append("# Chatbot validation results")
lines.append("")
lines.append("Date: " + str(date.today()))
lines.append("")
lines.append("Accurate = the answer matches the dataset. Relevant = it answers the question.")
lines.append("")
lines.append("| # | Type | Question | Keyword | Result | Answer | Accurate | Relevant |")
lines.append("|---|---|---|---|---|---|---|---|")

passed = 0
number = 0
for row in questions:
    number = number + 1
    answer = get_answer(row["question"])
    if row["expected_keyword"].lower() in answer.lower():
        result = "PASS"
        passed = passed + 1
    else:
        result = "FAIL"
    print(str(number) + ". [" + result + "] " + row["question"])
    short_answer = answer.replace("\n", " ").replace("|", "/")[:150]
    lines.append("| " + str(number) + " | " + row["type"] + " | " + row["question"]
                 + " | " + row["expected_keyword"] + " | " + result + " | " + short_answer
                 + " | Y/N | Y/N |")

lines.append("")
lines.append("Keyword check: passed " + str(passed) + " of " + str(number) + " questions.")
lines.append("Accuracy: TO FILL of " + str(number) + ".")
lines.append("Relevance: TO FILL of " + str(number) + ".")

with open(MAIN_FOLDER / "docs" / "validation-results.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print("Passed " + str(passed) + " of " + str(number) + " questions.")
print("Report saved to docs/validation-results.md")
