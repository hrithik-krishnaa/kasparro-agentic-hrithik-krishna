from crewai import Task
from agents.faq_agent import faq_agent

faq_task = Task(
    description="""
    Answer at least 5 of the generated user questions.
    Use ONLY the provided product data.
    Do NOT hallucinate.
    Output must be structured JSON FAQ format.
    """,
    expected_output="JSON FAQ page with minimum 5 Q&A",
    agent=faq_agent
)
