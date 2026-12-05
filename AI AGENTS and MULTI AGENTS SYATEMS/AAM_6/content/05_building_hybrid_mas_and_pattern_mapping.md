# 05. Building Hybrid MAS & Pattern Mapping

[← Previous Module: 04. Building Decentralized MAS](04_building_decentralized_mas_with_langchain.md) | [Master Navigation Summary](summary.md) | [Next Module: 06. Introduction to CrewAI Framework →](06_introduction_to_crewai_framework.md)

---

## 1. Hybrid MAS Architecture in LangChain

In a **Hybrid MAS**, a central Orchestrator handles initial task routing, but agents are empowered to communicate directly peer-to-peer to resolve complex multi-part requests.

```
                         ┌─────────────────────────┐
                         │       ORCHESTRATOR      │ (Initial Route)
                         └────────────┬────────────┘
                                      │
        ┌─────────────────────────────┴─────────────────────────────┐
        ▼                                                           ▼
┌───────────────┐                  Peer-to-Peer             ┌───────────────┐
│ Product Agent │ ◄───────────────────────────────────────► │ Policy Agent  │
└───────────────┘                   Context                 └───────────────┘
```

---

## 2. Relating Design Patterns to Architectures

| Pattern | Description | Best Architecture Fit | Why It Fits |
| :--- | :--- | :--- | :--- |
| **Manager / Worker** | Central agent delegates tasks to specialized workers. | **Centralized / Hybrid** | Clear hierarchy, error management, and task control. |
| **Peer / Swarm** | Agents coordinate autonomously via local rules. | **Decentralized** | Fault-tolerant, scalable, emergent behavior. |
| **Pipeline** | Sequential step-by-step handoff (Research -> Draft -> Edit). | **Centralized / Hybrid** | Requires orchestration to enforce execution order. |
| **Specialists** | Agents with deep domain expertise. | **Hybrid** | Combines global route management with specialized domain execution. |

---

## 3. Limitations of Manual LangChain MAS Orchestration

While LangChain is powerful, building complex multi-agent systems manually in raw Python scripts introduces friction:
* Manual state management and prompt wiring.
* Complex boilerplate to handle inter-agent communication.
* Difficult shared memory management across multi-agent workflows.

This leads directly into **CrewAI**—a framework purpose-built for multi-agent orchestration.

---

[← Previous Module: 04. Building Decentralized MAS](04_building_decentralized_mas_with_langchain.md) | [Master Navigation Summary](summary.md) | [Next Module: 06. Introduction to CrewAI Framework →](06_introduction_to_crewai_framework.md)
