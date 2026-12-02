# UniBot - University Information Chatbot

UniBot answers common questions from university students about registration,
exams, fees, the library, residential colleges and student services.

CSC649 Special Topics in Computer Science - Group 06

## Team

| Name | GitHub username | Role |
|------|-----------------|------|
| MUHAMMAD AMMAR BIN MOHD AZHAM | muhd-ammar-sc | Project Leader & Domain Specialist |
| NUR ANIS SYAFIAH BINTI AZHARI | AnisSyafiah | Back-end Developer |
| PUTERI SAIDATINA FATIMAH DEWI SUKMA BINTI IAZMEE | puteridewi | Front-end Developer |


## Domain and dataset

- Domain: university campus and student service information
- Dataset: data/dataset.csv, with two columns (Question, Answer)
- Number of question-answer pairs: 34
- Topics: registration, exams, fees, library, residential college, student services
- Sources: written by the Domain Specialist and checked against official university
  pages (listed in data/SOURCES.md)
- No personal data (names, IC numbers, phone numbers, student records) is in the dataset.

## Prompts

- prompts/system_prompt.txt - the rules for the chatbot (stay on university topics,
  use only the dataset, short answers, reply "Sorry ..." when it cannot answer)
- prompts/answer_template.txt - the prompt for each question, filled with the closest
  dataset answers and the student's question

## Architecture

Dataset -> retrieval (closest question) -> prompt with the retrieved answer -> LLM or API
-> user interface. See docs/architecture.md for the diagram.

## Model

- Model or API: Google Gemini API (gemini-flash-latest), called with the google-genai Python library

- Why we chose it:
  - Free API key from Google AI Studio, so the group pays nothing
  - No GPU or large model download needed, so it runs on any laptop and in GitHub Codespaces
  - The Flash model is fast and good at short, clear answers, which suits student questions
  - It accepts a system instruction, so our rules in prompts/system_prompt.txt are followed
  - If there is no key or no internet, get_answer() returns the closest dataset answer,
    so the chatbot still works during the demo
    
- Main parameters:
  - model: gemini-flash-latest (can be changed with MODEL_NAME in .env)
  - temperature: 0.2 (low, so answers stay close to the dataset and do not make things up)
  - system instruction: prompts/system_prompt.txt (6 rules: university topics only, use only
    the context, Sorry reply, 2-4 sentences, Malay if asked in Malay, no personal data)
  - context: the 3 closest question-answer pairs from data/dataset.csv
  - similarity threshold: 0.3 (below this the question is out of domain and the bot replies
    "Sorry ..." without calling the model)
  - API key: read from .env (API_KEY), never committed

## Project structure

| Path | What goes there |
|------|-----------------|
| README.md | This file |
| data/ | Custom dataset and data sources |
| prompts/ | Prompt templates for the chatbot |
| src/ | Backend: model or API and retrieval |
| app/ | Frontend: the chatbot user interface |
| tests/ | Sample questions, expected answers and test scripts |
| docs/ | Weekly progress, validation results, architecture, screenshots, slides |
| requirements.txt | Packages needed to run the project |
| .env.example | Names of the settings you need (no real keys) |

## How to run

1. Open the repository in a codespace (Code -> Codespaces -> Create codespace on main).
2. Install the packages:

```
pip install -r requirements.txt
```

3. Copy the settings file and put your own key in .env:

```
cp .env.example .env
```

4. Start the app: http://127.0.0.1:5000/

## Tests

```
pytest -v
python tests/run_questions.py
```

- tests/test_dataset.py checks the dataset: columns, at least 30 pairs, no empty rows,
  no duplicates, no IC or phone numbers.
- tests/test_chatbot.py asks the chatbot every question in tests/test_questions.csv.
- tests/run_questions.py saves the validation report to docs/validation-results.md,
  where every answer is also marked for accuracy and relevance.
- GitHub Actions runs the tests on every push and pull request (see the Actions tab).

## Demo

- Video: https://drive.google.com/file/d/1RMVNBWcPzap5VDALAxf0GSfnh6eXQ6OJ/view?usp=sharing
- Screenshots: docs/screenshots/
- **Presentation Slides:** [View Final UniBot Presentation](https://canva.link/y6vq1i60rc2o57b)

  **Note:** This link contains our group's actual completed presentation slides. An incomplete version was accidentally attached earlier because our group had two different copies of the presentation. Please refer to this link for the correct final version.


## Limitations

- It only knows what is in the dataset. Questions outside the dataset get a "Sorry" reply.
- Validation (docs/validation-results.md): 26 of 27 answers accurate, 27 of 27 relevant.
- Gemini can add details that are not in the dataset. For example, it gave the library a fixed opening time, but PTAR hours differ by branch.
- Retrieval matches words, not meaning, so a question worded very differently can get the Sorry reply (e.g. "What is my UiTM student email address?"). Malay questions are also weak.

## GenAI use

This project is at Tahap 3 (Kolaborasi Hibrid), as allowed by the CSC649 brief.

| Tool | Used by | What it helped with |
|------|---------|---------------------|
| Claude (Anthropic) | Muhammad Ammar | Step-by-step GitHub and Codespaces guides, first drafts of the dataset answers, prompt templates, test scripts, the CI workflow, README text and the presentation slides |
| Claude (Anthropic) | Anis | Starter code for the retrieval and Gemini API call in src/chatbot.py |
| Claude (Anthropic) | Puteri | Starter code for the Flask app, HTML, CSS and JavaScript chat page |
| Google Gemini API | The chatbot itself | Writes UniBot's replies from the retrieved dataset answers (this is the model, not a writing tool) |

How we used it:

- AI gave drafts and starter code. We reviewed, edited, tested and committed every part ourselves.
- Every dataset answer was checked against official UiTM pages (listed in data/SOURCES.md).
- All code runs through our own tests (32 tests, GitHub Actions) and was validated by hand
  (docs/validation-results.md).
- Every member can explain their own part. The FSKM GenAI declaration is completed by each member.
