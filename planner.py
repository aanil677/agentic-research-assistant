from llm import get_llm

def plan_research(topic: str) -> str:
    llm = get_llm()

    prompt = f"""
    Break this topic into 5 interesting research questions.

    Topic: {topic}

    Return a numbered list.
    """

    response = llm.invoke(prompt)
    return response.content
