from llm import get_llm

def write_report(topic: str, findings: str) -> str:
    llm = get_llm()

    prompt = f"""
    Write a polished markdown research report.

    Topic: {topic}

    Insights:
    {findings}

    Include:
    - Title
    - Executive summary
    - Key sections
    - Conclusion
    """

    response = llm.invoke(prompt)
    return response.content
