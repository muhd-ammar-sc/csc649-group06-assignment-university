
# Architecture

## System flow

```mermaid
flowchart LR
    U[Student] --> UI[Web page - app/templates and app/static]
    UI -->|POST /api/chat| F[Flask - app/app.py]
    F --> B[get_answer - src/chatbot.py]
    B --> R[Retrieval: 3 closest questions]
    R --> D[(Dataset - data/dataset.csv)]
    R --> P[Prompt - prompts/]
    P --> M[Gemini API]
    M --> B
    B --> F
    F --> UI
```

## Parts

| Part | Folder | Owner | What it does |
|------|--------|-------|--------------|
| Dataset | data/ | Domain Specialist | 34 university question-answer pairs |
| Prompts | prompts/ | Domain Specialist | Rules and template for the model |
| Retrieval and model | src/ | Backend Developer | Finds the closest answers, asks Gemini |
| Web app | app/ | Frontend Developer | Chat page (HTML, CSS, JavaScript) and Flask |
| Tests | tests/ | Project Leader | Sample questions, dataset checks, CI |

## Out-of-domain questions

If no dataset question is close enough (score below 0.3), get_answer() replies
"Sorry, I can only answer questions about university matters ..." without calling the model.

## Without an API key

If there is no key in .env or the API call fails, get_answer() returns the closest
dataset answer, so the chatbot still works during the demo.
```

