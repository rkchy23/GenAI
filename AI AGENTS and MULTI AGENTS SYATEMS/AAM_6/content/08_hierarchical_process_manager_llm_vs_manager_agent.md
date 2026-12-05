# 08. Hierarchical Process: Manager LLM vs. Manager Agent

[← Previous Module: 07. Core Components of CrewAI](07_core_components_of_crewai.md) | [Master Navigation Summary](summary.md) | [Next Module: 09. Hands-on Building First CrewAI System →](09_hands_on_building_first_crewai_system.md)

---

## 1. Concept of Hierarchical Execution

In CrewAI's **Hierarchical Process**, task delegation is managed by a top-level manager entity that evaluates tasks and assigns them to worker agents dynamically.

This natively implements the **Manager / Worker Design Pattern**.

```
                        ┌──────────────────────────┐
                        │      MANAGER ENTITY      │
                        │ (Manager LLM or Agent)   │
                        └────────────┬─────────────┘
                                     │ Dynamic Delegation
                                     ▼
             ┌────────────────────────────────────────────────┐
             │            WORKER AGENT POOL                   │
             │   ┌──────────────┐          ┌──────────────┐   │
             │   │ Researcher   │          │    Writer    │   │
             │   └──────────────┘          └──────────────┘   │
             └────────────────────────────────────────────────┘
```

---

## 2. Approach 1: Manager LLM (Lightweight Routing)

Instead of creating a full custom agent, you pass an LLM model string or instance directly to `manager_llm`:

```python
from crewai import Crew, Process

crew = Crew(
    agents=[researcher_agent, analyst_agent, writer_agent],
    tasks=[task1, task2],
    process=Process.hierarchical,
    manager_llm="gemini/gemini-2.5-flash"
)
```

---

## 3. Approach 2: Custom Manager Agent (Programmable Oversight)

For complex domain logic, you create an explicit `Agent` with tools, backstory, and custom instructions:

```python
from crewai import Agent, Crew, Process

manager_agent = Agent(
    role="Senior Data Project Manager",
    goal="Break down complex queries into sub-tasks for specialist workers.",
    backstory="You are an experienced PM at a data firm ensuring quality output.",
    tools=[search_tool],
    llm=llm
)

crew = Crew(
    agents=[researcher_agent, analyst_agent, writer_agent],
    tasks=[task1, task2],
    manager_agent=manager_agent,
    process=Process.hierarchical
)
```

---

## 4. Manager LLM vs. Custom Manager Agent Comparison

| Feature | Manager LLM | Custom Manager Agent |
| :--- | :--- | :--- |
| **Setup Overhead** | Minimal; pass model string directly. | Requires instantiating a full `Agent` object. |
| **Custom Persona** | Generic default manager prompt. | Explicit backstory, role, and custom prompt rules. |
| **Tool Access** | Cannot use specialized external tools directly. | Can be equipped with validation tools (e.g. code executor, search). |
| **Use Case** | Standard task delegation across clear worker roles. | Complex workflows requiring manager-level verification before approval. |

---

## 5. Summary & Transition

Hierarchical execution gives CrewAI systems central oversight without manual routing scripts.

In **Module 09**, we walk through building a complete **Hands-on CrewAI System**.

---

[← Previous Module: 07. Core Components of CrewAI](07_core_components_of_crewai.md) | [Master Navigation Summary](summary.md) | [Next Module: 09. Hands-on Building First CrewAI System →](09_hands_on_building_first_crewai_system.md)
