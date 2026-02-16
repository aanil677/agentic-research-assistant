from llm import get_llm

def research_questions(questions: str) -> str:
    llm = get_llm()

    prompt = f"""
    Answer the following research questions with concise insights.

    Questions:
    {questions}

    Provide clear, informative findings.
    """

    response = llm.invoke(prompt)
    return response.content
