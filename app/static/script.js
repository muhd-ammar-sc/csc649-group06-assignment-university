
// ======================================
// UniBot - Frontend Chat Functionality
// Frontend Developer: Puteri
// ======================================

document.addEventListener("DOMContentLoaded", () => {

    const chatForm = document.getElementById("chat-form");
    const questionInput = document.getElementById("question-input");
    const chatMessages = document.getElementById("chat-messages");
    const sendButton = document.getElementById("send-btn");
    const newChatButton = document.getElementById("new-chat-btn");
    const welcomeScreen = document.getElementById("welcome-screen");

    // Display a message in the conversation.
    function addMessage(text, sender) {

        if (welcomeScreen) {
            welcomeScreen.remove();
        }

        const message = document.createElement("div");

        message.className = `message ${sender}-message`;

        const label = document.createElement("strong");
        label.textContent = sender === "user" ? "You" : "UniBot";

        const content = document.createElement("p");
        content.textContent = text;

        message.appendChild(label);
        message.appendChild(content);

        chatMessages.appendChild(message);

        chatMessages.scrollTop = chatMessages.scrollHeight;

        return message;
    }

    // Send question to the Flask backend.
    async function sendQuestion(question) {

        const cleanedQuestion = question.trim();

        if (!cleanedQuestion) return;

        addMessage(cleanedQuestion, "user");

        questionInput.value = "";
        sendButton.disabled = true;
        sendButton.textContent = "Sending...";

        const loadingMessage = addMessage(
            "UniBot is preparing an answer...",
            "bot"
        );

        try {

            const response = await fetch("/api/chat", {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: cleanedQuestion
                })
            });

            const data = await response.json();

            loadingMessage.remove();

            if (!response.ok) {
                throw new Error(
                    data.error || "Unable to process your question."
                );
            }

            addMessage(data.answer, "bot");

        } catch (error) {

            loadingMessage.remove();

            addMessage(
                error.message || "Sorry, something went wrong. Please try again.",
                "bot"
            );

        } finally {

            sendButton.disabled = false;
            sendButton.textContent = "Send";
            questionInput.focus();

        }
    }

    // Handle normal form submission.
    chatForm.addEventListener("submit", (event) => {

        event.preventDefault();

        sendQuestion(questionInput.value);

    });

    // Handle suggested questions.
    document.querySelectorAll(".suggestion-btn").forEach((button) => {

        button.addEventListener("click", () => {

            const question = button.dataset.question;

            sendQuestion(question);

        });

    });

    // Start a new conversation.
    newChatButton.addEventListener("click", () => {

        chatMessages.innerHTML = "";

        if (welcomeScreen) {
            chatMessages.appendChild(welcomeScreen);
        }

        questionInput.value = "";
        questionInput.focus();

    });

});
