# AI Tool-Governed Hello World Agent

## Overview

This project implements a **tool-governed AI agent** capable of
generating a minimal runnable "Hello World" application based strictly
on the technology stack of a registered project.

The agent is designed with:

-   Structured tool-calling
-   Strict scope enforcement
-   Prompt injection resistance
-   Anti-hallucination policy
-   Explicit conversation state management
-   Clean separation of architectural concerns

This repository demonstrates not only how to build an AI agent --- but
how to build one **safely, predictably, and professionally**.

------------------------------------------------------------------------

# Architectural Philosophy

This project was designed around five core engineering principles:

1.  **Determinism over creativity**
2.  **Explicit state over implicit memory**
3.  **Tool-first architecture**
4.  **Strict scope enforcement**
5.  **Prompt as configuration, not inline logic**

The objective is to treat the LLM as a probabilistic decision engine
governed by deterministic infrastructure.

------------------------------------------------------------------------

# Project Structure

    app/
    │
    ├── main.py
    ├── agents/
    │   └── hello_world_agent.py
    ├── tools/
    │   ├── project_tech.py
    │   └── registry.py
    ├── services/
    │   └── project_catalog.py
    ├── state/
    │   └── session_state.py
    ├── config/
    │   └── settings.py
    └── prompts/
        └── hello_world_agent.system.txt

------------------------------------------------------------------------

# Architectural Decisions

## 1. Agents Layer

The `agents/` directory contains orchestration logic only.\
Agents bind:

-   Model
-   Tools
-   System prompt

They do not contain business logic.\
This prevents tight coupling and keeps responsibilities clear.

------------------------------------------------------------------------

## 2. Tools Layer

Tools are deterministic adapters that:

-   Receive structured arguments
-   Call domain services
-   Return structured, predictable output

Tools do not interpret user intent.\
They are fully testable without the LLM.

------------------------------------------------------------------------

## 3. Services Layer

The `services/` directory contains business logic.

Example:

``` python
class ProjectCatalog:
    def get_tech_stack(self, project_name: str) -> dict:
```

This separation allows:

-   Easier testing
-   Infrastructure replacement
-   Production scalability

------------------------------------------------------------------------

## 4. Prompt as Configuration

System prompts are stored under `prompts/`.

Why?

-   Prompts are configuration, not code
-   They are version-controlled
-   They can be reviewed in pull requests
-   They avoid hidden prompt logic inside Python files

Prompt loading is centralized and secure.

------------------------------------------------------------------------

## 5. Explicit Conversation State

Instead of relying on LLM memory, session state is stored explicitly:

``` python
@dataclass
class SessionState:
    active_project: Optional[str]
```

This ensures:

-   Deterministic behavior
-   Injection resistance
-   Clear session management

------------------------------------------------------------------------

# Security Model

## Tool-Governed Generation

The agent must call:

    get_project_technologies(project_name)

Before generating any code.

The tool output is the single source of truth.

User-provided technologies are ignored.

------------------------------------------------------------------------

## Prompt Injection Defense

The system prompt enforces:

-   Non-overridable rules
-   Ignoring override attempts
-   Strict scope control

Additionally:

-   Temperature is set to 0.0
-   Output is validated
-   Tool usage is mandatory

------------------------------------------------------------------------

## Anti-Hallucination Policy

The agent:

-   Never assumes missing technologies
-   Never invents frameworks
-   Stops execution if insufficient data is available

------------------------------------------------------------------------

# Limitations

-   In-memory session state (not persistent)
-   Simplified project name parsing
-   No runtime schema validation of model output
-   Not production-hardened (educational reference architecture)

------------------------------------------------------------------------

# Production Hardening Roadmap

To evolve into production:

-   Add response validation layer
-   Persist session state in Redis/PostgreSQL
-   Add structured logging
-   Add telemetry for tool usage
-   Implement automated prompt regression tests
-   Add guardrail validation middleware

------------------------------------------------------------------------

# Conclusion

This project demonstrates controlled AI execution through:

-   Tool-governed generation
-   Deterministic state management
-   Secure prompt architecture
-   Clean architectural separation

It illustrates how to build AI systems that are predictable, secure, and
professionally structured.
