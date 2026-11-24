# Asks the chatbot every question in tests/test_questions.csv
# Run from the main folder with: pytest -v

import csv
import os
from pathlib import Path

import pytest

# GitHub Actions has no API key, so these tests only run in the codespace
if os.getenv("CI"):
    pytest.skip("Chatbot tests only run in the codespace", allow_module_level=True)

# Skip until the Backend Developer adds get_answer() in src/chatbot.py
chatbot = pytest.importorskip("src.chatbot", reason="src/chatbot.py is not ready yet")

QUESTIONS_FILE = Path(__file__).parent / "test_questions.csv"

with open(QUESTIONS_FILE, newline="", encoding="utf-8") as f:
    QUESTIONS = list(csv.DictReader(f))


@pytest.mark.parametrize("row", QUESTIONS, ids=[row["question"] for row in QUESTIONS])
def test_chatbot_answer(row):
    answer = chatbot.get_answer(row["question"])
    assert isinstance(answer, str), "get_answer() must return text"
    assert answer.strip() != "", "The chatbot gave an empty answer"
    assert row["expected_keyword"].lower() in answer.lower()
