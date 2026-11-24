
import streamlit as st


# UniAssist - University Information Chatbot
# Frontend Developer: Puteri


st.set_page_config(
    page_title="UniAssist - University Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Page Header

st.title("🎓 UniAssist")
st.caption("University Information Chatbot")

st.markdown(
    """
    Welcome to **UniAssist**!

    Ask me questions about university services,
    academic information, campus facilities,
    and student support.
    """
)

st.divider()


# Session State

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display Chat History

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Backend Integration

def get_chatbot_response(question):
    """
    Connects the frontend to the backend.

    Expected backend interface:
        get_answer(question)

    Expected return:
        A string containing the chatbot answer.
    """

    from src.chatbot import get_answer

    return get_answer(question)


# User Chat Input

question = st.chat_input(
    "Ask your university-related question..."
)

if question:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate chatbot response
    with st.chat_message("assistant"):

        with st.spinner("UniAssist is thinking..."):

            try:
                answer = get_chatbot_response(question)

                if answer is None or not str(answer).strip():
                    answer = (
                        "Sorry, I couldn't find a suitable answer. "
                        "Please try asking another question."
                    )
                else:
                    answer = str(answer)

            except Exception:
                answer = (
                    "Sorry, the chatbot service is currently "
                    "unavailable. Please try again later."
                )

                st.warning(
                    "Backend connection is not available yet. "
                    "Please check the backend integration."
                )

        st.markdown(answer)

    # Save chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# Clear Conversation

if st.session_state.messages:

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Footer

st.divider()

st.caption(
    "UniAssist | CSC649 Group 06 | UiTM Shah Alam"
)
