# Stateful LLM Chatbot with Langroid

A Python AI engineering project comparing independent LLM requests with stateful conversational agents using Langroid.

## Architecture

```mermaid
flowchart TD
 Q1[First query] --> L1[Direct LLM call]
 Q2[Follow-up query] --> L2[Independent LLM call]
 U[User messages] --> A[Langroid ChatAgent]
 A <--> H[Conversation history]
 A --> M[Configured LLM]
```

| Feature | Direct calls | ChatAgent |
| --- | --- | --- |
| Conversation history | Not supplied | Managed by agent |
| Follow-up context | Not explicitly retained | Available within session |
| Interface | Two independent calls | Interactive terminal chatbot |

## Implementation
The project configures a model through environment variables, uses a temperature of 0.7 and a maximum output of 500 tokens, extracts response content, and supports an interactive loop that exits on quit.

## Getting started
Use Python 3.11 or newer. Create and activate a virtual environment, then run:

```bash
pip install -e .
```

Copy .env.example to .env and enter your own authorized model and API credentials. Never commit the .env file. Endpoint configuration and model compatibility depend on the provider and Langroid version.

```bash
python chat_agent.py
python chat_agent.py --direct
python -m pytest -v
```

The first command starts the chatbot; the second demonstrates independent requests. Both require working API configuration and may incur provider charges. Unit tests use mocks and do not require API access.

## Illustrative conversation
The following is an expected example, not a recorded API result:

- User: Is 5 a prime number?
- Assistant: Yes.
- User: What about 15?
- Assistant: No, 15 is divisible by 3 and 5.

## Skills demonstrated
Python, Langroid, LLM integration, conversational state, agent configuration, CLI development, environment variables, and automated testing.

## Limitations
Conversation history is session-scoped, not durable storage. Model responses may vary. Live API behavior and test execution have not been independently verified.

## Academic context
Adapted from completed university coursework. Portfolio documentation, CLI entry point and mock-based tests were prepared with AI assistance.
