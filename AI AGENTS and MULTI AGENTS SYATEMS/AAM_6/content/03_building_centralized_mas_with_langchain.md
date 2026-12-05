# 03. Building Centralized MAS with LangChain

[← Previous Module: 02. Building a ReAct Agent](02_building_react_agent_with_langchain.md) | [Master Navigation Summary](summary.md) | [Next Module: 04. Building Decentralized MAS with LangChain →](04_building_decentralized_mas_with_langchain.md)

---

## 1. Scenario: Centralized Customer Support System

In a **Centralized MAS**, a central Orchestrator (Manager) intercepts all user queries and routes them to specialized Worker agents:

```
                         ┌─────────────────────────┐
                         │   CENTRAL ORCHESTRATOR  │
                         │    (Manager Agent)      │
                         └────────────┬────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        ▼                             ▼                             ▼
┌───────────────┐             ┌───────────────┐             ┌───────────────┐
│ Product Agent │             │ Policy Agent  │             │ General Agent │
│   (Worker)    │             │   (Worker)    │             │   (Worker)    │
└───────────────┘             └───────────────┘             └───────────────┘
```

---

## 2. Design Pattern Realization: Manager / Worker

* **Manager**: Central router analyzing user intent.
* **Workers**:
  * `Product Agent`: Provides product specs and catalog details.
  * `Policy Agent`: Answers warranty, refund, and shipping policy queries.
  * `General Agent`: Fallback for conversational or general queries.

---

## 3. Workflow Steps

1. User sends a query (e.g. *"What is the warranty policy for the X1 Laptop?"*).
2. The Orchestrator classifies intent and selects `Policy Agent`.
3. The Policy Agent processes the query using its domain tools/prompts.
4. The output returns through the Orchestrator to the user.

---

## 4. Summary & Transition

Centralized LangChain systems provide clear oversight but require manual routing logic.

In **Module 04**, we build a **Decentralized Multi-Agent System** where agents self-organize without a central manager.

---

[← Previous Module: 02. Building a ReAct Agent](02_building_react_agent_with_langchain.md) | [Master Navigation Summary](summary.md) | [Next Module: 04. Building Decentralized MAS with LangChain →](04_building_decentralized_mas_with_langchain.md)
