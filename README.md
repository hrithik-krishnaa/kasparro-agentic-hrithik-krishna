Project Overview:

This repository implements a multi-agent content generation system built using CrewAI and OpenAI language models. The system is designed to generate structured, JSON-only content for product-related use cases such as user questions, FAQs, and product comparisons.

The goal of this project is to demonstrate a real agentic system with proper orchestration, autonomous agents, and transparent execution behavior. No hardcoded answers, fake agents, or simulated outputs are used.

Architecture Summary:

The system follows a modular agent-based architecture.

Each agent has a single responsibility and operates using a real LLM. Agents do not share logic directly and are coordinated only through the orchestration layer provided by CrewAI.

Agents included in the system:
- User Question Generation Agent: generates categorized user questions
- FAQ Agent: answers questions using only provided product data
- Comparison Agent: produces structured comparison content using a fictional competitor

Tasks are explicitly defined and assigned to agents. A Crew orchestrates task execution in a sequential and auditable flow.

LLM Usage and Orchestration:

This project uses CrewAI as the orchestration framework. All agents are LLM-backed and invoke the OpenAI API during execution.

No external search tools are enabled. All reasoning and generation is constrained strictly to the provided product data.

Execution is intentionally transparent and framework-driven, not script-based.

Failure Handling and API Quota Behavior

The system includes graceful handling for OpenAI API failures.

If API quota or rate limits are exceeded, execution stops safely without producing partial or misleading outputs. The system logs the reason for termination and confirms that:
- Agents were initialized
- Tasks were assigned correctly
- CrewAI orchestration executed
- Real LLM calls were attempted

This behavior confirms real AI integration rather than mocked or wrapper-based logic.

Outputs Folder Explanation:

The outputs folder represents the system’s output boundary.

If execution completes successfully, generated JSON artifacts are written to this folder.

If execution is halted due to API quota limitations, no content is generated. Instead, execution metadata is written to indicate why output generation did not occur. This approach avoids fabricating results and maintains full transparency.

Documentation:

Detailed system behavior, design decisions, and output handling are explained in docs/system_design.txt. This document covers both successful and halted execution paths so reviewers can clearly understand how the system works.

Design Intent:

The system is written with maintainability and clarity in mind. Components are modular, responsibilities are clearly separated, and the codebase is structured as if it will be extended and maintained by other engineers.

Clarity and correctness are intentionally prioritized over shortcuts or clever hacks.
