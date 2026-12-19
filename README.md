# Multi-Agent AI Document Assistant

A Langroid-based Python application that coordinates specialized LLM agents to discover documents, summarize their contents and create reports.

## Architecture
```mermaid
flowchart TD
 U[User request] --> O[Orchestrator]
 O --> S[Search tool]
 O --> M[Summarizer tool]
 O --> F[Local file tools]
 S --> SA[Search agent]
 M --> MA[Summarizer agent]
 SA --> F
 MA --> F
 O --> D[DoneTool response]
```

The orchestrator decomposes requests into sequential tool calls. Search and summarization are delegated to fresh specialist agents. The orchestrator combines their results and can create a new report on explicit request.

## Setup
Use Python 3.11+ in a virtual environment. From the repository root:

```bash
pip install -e .
```

Copy .env.example to .env and configure your own authorized model credentials. The default workspace contains original sample documents.

```bash
python multi_agent_assistant.py "Find documents about music and summarize each."
python multi_agent_assistant.py "Find budgeting documents and create a Markdown summary in report.md."
python -m pytest -v
```

These examples illustrate intended behavior, not verified outputs. Live agent commands require a working API and may incur charges. Mock-based tests do not require live requests.

## Design decisions
- Orchestrator temperature: 0.1; summarizer temperature: 0.3.
- Fresh specialist instances for each request.
- Workspace containment checks and UTF-8 file operations.
- Exclusive creation prevents accidental overwrites.
- No vector database or embedding index: relevance is assessed by the LLM.

## Limitations
This is a trusted local demonstration, not a hardened sandbox. Use only non-sensitive sample documents because their contents may be sent to the model provider. Prompt instructions cannot guarantee protection against prompt injection, complete search coverage, accurate summaries or sequential execution. Workspace checks do not prevent every concurrent filesystem attack. Tests and live API behavior have not been verified.

## Academic context
Adapted from completed university coursework. Portfolio documentation, CLI, workspace safeguards, sample documents and mock-based tests were prepared with AI assistance.
