from crewai import Task
from agents.question_agent import question_agent

question_task = Task(
    description="""
    Using the provided product data, generate AT LEAST 15 user questions.
    Categorize them into:
    - Informational
    - Usage
    - Safety
    - Purchase
    - Comparison

    Output must be VALID JSON only.
    Do not include explanations.
    """,
    expected_output="JSON list with minimum 15 categorized questions",
    agent=question_agent
)
