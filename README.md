Project Overview:

This repository implements a multi-agent content generation system using CrewAI and OpenAI language models.
The system is designed to generate structured, JSON-only content for product-related use cases such as user questions, FAQs, and product comparisons. The focus of this project is to demonstrate a real agentic system with proper orchestration, autonomous agents, and transparent execution behavior.

How to Run the Project:

1. Clone the repository

Open a terminal and run:
git clone https://github.com/hrithik-krishnaa/kasparro-agentic-hrithik-krishna.git  
cd kasparro-agentic-hrithik-krishna

2. Create and activate a virtual environment

For Windows (PowerShell):
python -m venv venv  
venv\Scripts\Activate.ps1

For macOS / Linux:
python3 -m venv venv  
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Set up environment variables

Create a file named .env in the project root directory and add:

OPENAI_API_KEY=your_openai_api_key_here

This project uses real OpenAI API calls. If the API key has no available quota, execution will stop safely and log the reason without generating outputs.

5. Run the system

python main.py

6. Expected behavior

If OpenAI API quota is available:
The system will execute all agents, complete all tasks, and generate structured JSON outputs in the outputs folder.

If OpenAI API quota is not available:
The system will still initialize real agents, assign tasks, and attempt real LLM calls. Execution will then stop gracefully due to quota limits, and execution metadata will be recorded instead of generating fake outputs.

System Architecture Summary:

The system follows a modular agent-based architecture.

Each agent has a single responsibility and operates using a real LLM. Agents do not share logic directly and are coordinated only through the orchestration layer provided by CrewAI.

Agents used in this system:
- User Question Generation Agent
- FAQ Answering Agent
- Product Comparison Agent

Tasks are explicitly defined and assigned to agents. A Crew orchestrates task execution in a sequential and auditable flow.

Outputs Folder Explanation:

The outputs folder represents the system’s output boundary.

If execution completes successfully, generated JSON artifacts are written to this folder.

If execution is halted due to OpenAI API quota or rate-limit restrictions, no content is generated. Instead, execution metadata is written to explain why output generation did not occur. This approach avoids fabricating results and ensures transparency.

Documentation:

Detailed system behavior, design decisions, and output handling are explained in docs/system_design.txt.

Design Intent:

This project prioritizes correctness, transparency, and maintainability.

The system is written as if it will be extended and maintained by other engineers. Clarity and honesty are intentionally prioritized over shortcuts or mocked behavior.
