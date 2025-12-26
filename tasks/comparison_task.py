from crewai import Task
from agents.comparison_agent import comparison_agent

comparison_task = Task(
    description="""
    Compare GlowBoost Vitamin C Serum with a fictional Product B.
    Product B must include name, ingredients, benefits, and price.
    No external data allowed.
    Output VALID JSON only.
    """,
    expected_output="Structured JSON comparison page",
    agent=comparison_agent
)
