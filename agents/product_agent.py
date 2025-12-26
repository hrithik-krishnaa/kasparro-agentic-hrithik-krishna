from crewai import Agent

product_agent = Agent(
    role="Product Understanding Agent",
    goal="Understand and summarize product data without adding new facts",
    backstory="You strictly work with provided structured data.",
    allow_delegation=False,
    verbose=True
)
