
# UniBot backend
# Finds the closest questions in the dataset, builds the prompt and asks the model.
# The rest of the project only needs one function: get_answer(question)

import csv
import math
import os
import re
from pathlib import Path

MAIN_FOLDER = Path(__file__).parent.parent
DATASET_FILE = MAIN_FOLDER / "data" / "dataset.csv"
SYSTEM_PROMPT_FILE = MAIN_FOLDER / "prompts" / "system_prompt.txt"
TEMPLATE_FILE = MAIN_FOLDER / "prompts" / "answer_template.txt"

SORRY_REPLY = (
    "Sorry, I can only answer questions about university matters. "
    "Please contact the student affairs office for more help."
)

# Read the API key from the .env file (the .env file is never committed)
try:
    from dotenv import load_dotenv
    load_dotenv(MAIN_FOLDER / ".env")
except ImportError:
    pass


def load_dataset():
    # Returns a list of rows. Each row has "Question" and "Answer".
    with open(DATASET_FILE, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def load_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


# ---------------- Retrieval: find the closest questions ----------------

# Common words that do not help to find the right question
STOP_WORDS = {
    "a", "an", "the", "i", "my", "me", "do", "does", "how", "what",
    "where", "when", "can", "is", "are", "to", "for", "of", "in",
    "on", "at", "and", "or", "should", "if", "it", "you", "your",
    "get", "after", "because", "am", "be", "with", "student",
    "students", "university", "there", "which", "who", "will",
    "this", "that", "from", "about", "any", "need", "now", "time",
    "much", "many", "so", "by", "was", "were", "new", "not", "no",
    "yes", "they", "them", "their", "has", "have", "than", "then",
    "also", "into", "may", "use", "each", "every", "only", "all"
}


def short_form(word):
    # "opening" -> "open", "fees" -> "fee"
    for ending in ["ing", "ed", "es", "s"]:
        if word.endswith(ending) and len(word) - len(ending) >= 4:
            return word[:-len(ending)]
    return word


def words_of(text):
    # "How do I pay my fees?" -> {"pay", "fee"}
    words = re.findall(r"[a-z0-9\-]+", text.lower())
    return set(short_form(word) for word in words if word not in STOP_WORDS)
