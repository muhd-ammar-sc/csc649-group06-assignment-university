
# Frontend and Backend Integration

## 1. Frontend Overview

The UniBot frontend is developed using Flask,
HTML, CSS and JavaScript.

Main files:

- app/app.py - Flask application and chat API
- app/templates/index.html - Chat interface
- app/static/style.css - Interface styling
- app/static/script.js - Chat interactions

## 2. Chat API

Endpoint:

POST /api/chat

Request:

{
    "question": "Where is the university library?"
}

Successful response:

{
    "answer": "The university library provides study spaces..."
}

## 3. Backend Integration

The frontend calls:

get_answer(question)

from:

src/chatbot.py

The backend processes the student's question
and returns a response.

## 4. Demo Fallback

If src/chatbot.py is not available,
the frontend temporarily uses get_demo_answer().

This allows the frontend to operate independently
during development.

## 5. Error Handling

The frontend handles:

- Empty questions
- Invalid JSON requests
- Backend errors
- Invalid chatbot responses

## 6. Running the Application

From the repository root:

python app/app.py

Open:

http://127.0.0.1:5000/
