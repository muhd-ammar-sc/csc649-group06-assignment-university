
from flask import Flask, render_template, request, jsonify
from pathlib import Path
import sys

app = Flask(__name__)

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# DEMO FALLBACK
# --------------------------------------------------

def get_demo_answer(question):
    question = question.lower().strip()
    question = question.replace("-", "")

    if "library" in question:
        return (
            "The university library provides study spaces, "
            "books and learning resources for students. "
            "Please check your university portal for opening hours."
        )

    elif "registration" in question or "register" in question:
        return (
            "Students can usually register for courses through "
            "the university student portal. Check the academic "
            "calendar for registration dates."
        )

    elif "wifi" in question:
        return (
            "Students should check the university IT services "
            "page for campus Wi-Fi access instructions."
        )

    elif "accommodation" in question or "hostel" in question:
        return (
            "For student accommodation information, contact "
            "the university residential or student affairs office."
        )

    else:
        return (
            "Sorry, I don't have enough information to answer "
            "that question yet. Please contact the relevant "
            "university department for assistance."
        )


# --------------------------------------------------
# BACKEND INTEGRATION
# --------------------------------------------------

def get_answer(question):
    """
    Use Fia's real chatbot backend when available.
    Use demo responses only if the backend module is absent.
    """

    try:
        from src.chatbot import get_answer as backend_get_answer

    except ModuleNotFoundError as error:

        if error.name not in ("src", "src.chatbot"):
            raise

        app.logger.info(
            "Real chatbot backend unavailable. Using demo mode."
        )

        return get_demo_answer(question)

    return backend_get_answer(question)


# --------------------------------------------------
# HOMEPAGE
# --------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# --------------------------------------------------
# CHAT API
# --------------------------------------------------

@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request. Please send a JSON object."
        }), 400

    question = data.get("question", "")

    if not isinstance(question, str) or not question.strip():
        return jsonify({
            "error": "Please enter a valid question."
        }), 400

    question = question.strip()

    try:
        answer = get_answer(question)

        if not isinstance(answer, str):
            app.logger.error(
                "Chatbot backend returned a non-string answer."
            )

            return jsonify({
                "error": "The chatbot returned an invalid response."
            }), 502

        return jsonify({
            "answer": answer
        }), 200

    except Exception:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": "Sorry, something went wrong. Please try again."
        }), 500


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)
