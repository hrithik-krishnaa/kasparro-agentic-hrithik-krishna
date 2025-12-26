from crewai import Agent

faq_agent = Agent(
    role="FAQ Answering Agent",
    goal="Answer user questions strictly using the provided product data",
    backstory=(
        "You are a careful AI agent. "
        "You must not add any new facts. "
        "All answers must be derived only from the given product information."
    ),
    verbose=True
)
