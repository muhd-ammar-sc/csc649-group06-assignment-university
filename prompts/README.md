# prompts

Owner: Project Leader & Domain Specialist

- system_prompt.txt - the rules the chatbot must follow (send it as the system message)
- answer_template.txt - the prompt for each question. The backend fills in:
  {context} = the closest question-answer pairs found in data/dataset.csv
  {question} = the question the student typed

Example for the backend:

    template = open("prompts/answer_template.txt", encoding="utf-8").read()
    prompt = template.format(context=context, question=question)
