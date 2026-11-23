
# UniAssist - Frontend Development Notes

## 1. Overview

The UniAssist frontend is developed using Streamlit.

It provides a simple chat interface that allows
university students to ask questions about
academic information, university services,
campus facilities and student support.

Frontend Developer: Puteri
Project: CSC649 Group 06
Domain: University Information (UiTM Shah Alam)

## 2. Frontend File Structure

The frontend implementation is located in:

app/
    streamlit_app.py
    README.md

The main application file is streamlit_app.py.

## 3. UI Components

The initial chatbot interface contains the following:

### 3.1 Page Header

Displays the UniAssist application name,
university chatbot description and welcome message.

### 3.2 Chat Message Display

Uses Streamlit chat_message components
to display user messages and chatbot responses.

### 3.3 Chat Input

Uses Streamlit chat_input to allow users
to enter university-related questions.

### 3.4 Session State

Uses st.session_state to maintain conversation
history when Streamlit reruns the application.

The messages are stored using:

st.session_state.messages

Each message contains:
- role: user or assistant
- content: message text

### 3.5 Loading Indicator

Uses st.spinner to indicate that the chatbot
is processing a question.

### 3.6 Error Handling

Displays a friendly message when the backend
cannot be reached or an answer cannot be generated.

### 3.7 Clear Chat

Provides a button to clear the current
conversation history.

## 4. Backend Integration

The frontend follows the agreed backend interface:

get_answer(question)

The backend module is expected at:

src/chatbot.py

The frontend sends the user's question
to the backend function.

Example:

from src.chatbot import get_answer

answer = get_answer(question)

The backend should return a string containing
the chatbot's response.

The frontend then displays the returned
answer in the chat interface.

## 5. Data Flow

1. User enters a question in the chat input.
2. Streamlit stores the user message in session state.
3. Frontend passes the question to get_answer(question).
4. Backend processes the question using the university
   dataset and LLM.
5. Backend returns the chatbot answer.
6. Frontend displays the answer.
7. Both messages remain in the conversation history.

## 6. Installation

Install the required Streamlit package:

pip install streamlit

The backend dependencies should also be installed
using the project's requirements.txt file.

## 7. Running the Frontend

From the project root directory, run:

streamlit run app/streamlit_app.py

Streamlit will provide a local browser URL
for accessing the chatbot interface.

## 8. Development Responsibilities

Puteri - Frontend Developer:
- Develop the chatbot user interface.
- Implement chat message display.
- Manage frontend session state.
- Connect the UI to the backend interface.
- Handle loading states and frontend errors.
- Improve usability and presentation.

## 9. Current Development Status

The initial Streamlit frontend skeleton has been
created.

Full chatbot responses depend on the backend
implementation of get_answer(question).

Further integration and testing will be performed
when the backend is ready.
