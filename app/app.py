
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# Temporary demonstration responses.
# These will be replaced by the real chatbot backend.
def get_demo_answer(question):
    question = question.lower().strip()
    question = question.replace("-","").replace(" ", " ")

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


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Chat API
@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    try:
        answer = get_demo_answer(question)

        return jsonify({
            "answer": answer
        }), 200

    except Exception:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": "Sorry, something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
