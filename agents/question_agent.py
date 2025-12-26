from crewai import Agent

question_agent = Agent(
    role="User Question Generation Agent",
    goal="Generate at least 15 realistic user questions about the product, grouped into categories",
    backstory=(
        "You are an AI agent that thinks like a real skincare customer. "
        "You analyze the product data and generate relevant questions "
        "covering usage, safety, benefits, purchase, and comparison."
    ),
    verbose=True
)
