
# src

Owner: Backend Developer / Model Integrator

- chatbot.py - the backend. The app and the tests only use one function:
  get_answer(question) -> the reply as text

How get_answer works:

1. Finds the 3 closest questions in data/dataset.csv (rare words count more)
2. If nothing is close enough, replies "Sorry, I can only answer ..."
3. Puts them into prompts/answer_template.txt, with prompts/system_prompt.txt as the rules
4. Asks the Gemini API (key in .env). With no key or no internet, it gives the
   closest dataset answer instead, so the demo always works

Try it in the terminal from the main folder:

    python src/chatbot.py
