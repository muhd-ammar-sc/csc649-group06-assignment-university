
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
    # Normalize common student expressions
    text = text.lower()

    text = re.sub(r"\bsign\s+up\b", "register", text)
    text = re.sub(r"\bsignup\b", "register", text)

    synonyms = {
        "enrol": "register",
        "enroll": "register",
        "enrolling": "register",
        "class": "course",
        "classes": "course",
        "subject": "course",
        "subjects": "course",
        "internship": "training",
        "industrial": "training",
        "practical": "training",
    }

    words = re.findall(r"[a-z0-9'-]+", text)

    processed_words = []

    for word in words:
        word = short_form(word)
        word = synonyms.get(word, word)

        if word not in STOP_WORDS:
            processed_words.append(word)

    return set(processed_words)



def word_weights(rows):
    # Rare words count more than common words
    count = {}

    for row in rows:
        for word in words_of(row["Question"] + " " + row["Answer"]):
            count[word] = count.get(word, 0) + 1

    weights = {}

    for word in count:
        weights[word] = math.log((len(rows) + 1) / (count[word] + 1)) + 1

    return weights


def score(question_words, row, weights):
    if not question_words:
        return 0.0

    in_question = words_of(row["Question"])

    total = 0.0
    found = 0.0

    problem_words = {"cannot", "unable", "problem", "issue", "fail"}
    question_has_problem = bool(question_words & problem_words)
    dataset_has_problem = bool(in_question & problem_words)

    for word in question_words:
        weight = weights.get(word, math.log(len(weights) + 1) + 1)
        total += weight

        if word in in_question:
            found += weight

    # Penalize mismatched registration intent
    if question_has_problem != dataset_has_problem:
        found *= 0.5

    return found / total


def find_best(question, rows, how_many=3):
    # Find the closest dataset questions
    question_words = words_of(question)
    weights = word_weights(rows)

    scored = []

    for row in rows:
        scored.append((score(question_words, row, weights), row))

    scored.sort(key=lambda pair: pair[0], reverse=True)

    return scored[:how_many]
def build_prompt(question, best_rows):
    # Put the closest question-answer pairs into the template
    context = ""

    for row in best_rows:
        context = context + "Q: " + row["Question"] + "\nA: " + row["Answer"] + "\n\n"

    template = load_text(TEMPLATE_FILE)

    return template.format(
        context=context.strip(),
        question=question
    )
# ---------------- Model: Gemini API, with a safe fallback ----------------

# Below this score, the question is not about the dataset
MIN_SCORE = 0.3



def ask_model(prompt):
    # Returns the model's reply, or None when there is no key or the call fails
    api_key = os.getenv("API_KEY", "")

    if api_key == "" or api_key == "put-your-key-here":
        return None

    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=os.getenv("MODEL_NAME", "gemini-3.5-flash-lite"),
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=load_text(SYSTEM_PROMPT_FILE),
                temperature=0.2,
            ),
        )

        return response.text.strip() if response.text else None

    except Exception as error:
        print("Model not used (" + str(error)[:100] + "). Using the dataset answer.")
        return None

def get_answer(question):
    # The one function the interface and the tests use
    if question.strip() == "":
        return "Please type a question."

    rows = load_dataset()
    best = find_best(question, rows)

    if len(best) == 0 or best[0][0] < MIN_SCORE:
        return SORRY_REPLY

    best_rows = [row for (row_score, row) in best]

    reply = ask_model(build_prompt(question, best_rows))

    if reply is None or not reply.strip() or reply.strip() == SORRY_REPLY:
        return best_rows[0]["Answer"]

    return reply
# ---------------- Try it in the terminal: python src/chatbot.py ----------------

if __name__ == "__main__":
    print("UniBot - type a question, or quit to stop")

    while True:
        question = input("You: ")

        if question.strip().lower() == "quit":
            break

        print("UniBot: " + get_answer(question))
        print()
