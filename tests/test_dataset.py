# Checks the custom dataset in data/dataset.csv
# Run from the main folder with: pytest -v

import csv
import re
from pathlib import Path

import pytest

DATASET = Path(__file__).parent.parent / "data" / "dataset.csv"

# Skip these tests until the Domain Specialist adds the dataset
pytestmark = pytest.mark.skipif(not DATASET.exists(),
                                reason="data/dataset.csv is not added yet")


def load_rows():
    # utf-8-sig also works for CSV files saved from Excel
    with open(DATASET, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def test_dataset_has_question_and_answer_columns():
    rows = load_rows()
    assert len(rows) > 0, "The dataset is empty"
    assert "Question" in rows[0], "Column 'Question' is missing"
    assert "Answer" in rows[0], "Column 'Answer' is missing"


def test_dataset_has_at_least_30_pairs():
    rows = load_rows()
    assert len(rows) >= 30, "Only " + str(len(rows)) + " pairs, need at least 30"


def test_no_empty_questions_or_answers():
    rows = load_rows()
    for line, row in enumerate(rows, start=2):
        assert row["Question"].strip() != "", "Empty question on line " + str(line)
        assert row["Answer"].strip() != "", "Empty answer on line " + str(line)


def test_no_duplicate_questions():
    rows = load_rows()
    questions = [row["Question"].strip().lower() for row in rows]
    assert len(questions) == len(set(questions)), "Some questions appear twice"


def test_no_ic_or_phone_numbers():
    # Data rule: no personal data such as IC numbers or phone numbers
    ic_number = re.compile(r"\d{6}-\d{2}-\d{4}")
    phone_number = re.compile(r"01\d-?\d{7,8}")
    rows = load_rows()
    for line, row in enumerate(rows, start=2):
        text = row["Question"] + " " + row["Answer"]
        assert not ic_number.search(text), "IC number on line " + str(line)
        assert not phone_number.search(text), "Phone number on line " + str(line)
