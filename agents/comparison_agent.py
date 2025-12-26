from crewai import Agent

comparison_agent = Agent(
    role="Product Comparison Agent",
    goal="Compare GlowBoost Vitamin C Serum with a fictional competitor using structured reasoning",
    backstory=(
        "You compare products logically. "
        "Product B must be fictional but consistent. "
        "You must not use external data."
    ),
    verbose=True
)
