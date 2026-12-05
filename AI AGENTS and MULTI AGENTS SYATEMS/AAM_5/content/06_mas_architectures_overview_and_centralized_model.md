# 06. MAS Architectures Overview & Centralized Model

[← Previous Module: 05. Perception, Action, Reasoning & Learning](05_mas_perception_action_reasoning_and_learning.md) | [Master Navigation Summary](summary.md) | [Next Module: 07. Decentralized MAS Architecture →](07_decentralized_mas_architecture.md)

---

## 1. MAS Architectures vs. Design Patterns

* **MAS Architecture**: The structural macro-blueprint defining how control, authority, and decision-making are distributed across agents (Centralized, Decentralized, Hybrid).
* **MAS Design Patterns**: Reusable interaction strategies guiding specific collaboration workflows within an architecture (Manager/Worker, Peer/Swarm, Federated Teams, Sequential Pipeline).

---

## 2. Centralized Architecture Model

In a **Centralized Architecture**, a single central controller oversees and directs all subordinate worker agents.

> **Analogy**: An orchestra conductor who holds the full score and directs each musician's timing.

```
                         ┌─────────────────────────┐
                         │   CENTRAL CONTROLLER    │
                         │   (Global Overview)     │
                         └────────────┬────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        ▼                             ▼                             ▼
┌───────────────┐             ┌───────────────┐             ┌───────────────┐
│ Worker Agent A│             │ Worker Agent B│             │ Worker Agent C│
│  (Executor)   │             │  (Executor)   │             │  (Executor)   │
└───────────────┘             └───────────────┘             └───────────────┘
```

---

## 3. Workflow of Centralized Systems

1. **Agents Report Observations**: Subordinate agents send local observations to the central controller.
2. **Controller Processes & Decides**: The central controller aggregates inputs into a global state and plans next actions.
3. **Controller Dispatches Commands**: Instructions are sent back to worker agents for execution.

---

## 4. Strengths & Limitations of Centralized MAS

### Core Strengths
* **Simplified Coordination & Debugging**: Single point of decision-making logic makes system behavior easy to trace.
* **Global Perspective**: Central controller makes globally optimal decisions with zero information asymmetry.
* **Strict Task Priority**: Ideal for industrial assembly lines and uniform SaaS applications.

### Key Limitations
* **Single Point of Failure**: If the central orchestrator crashes, all operations halt.
* **Scalability Bottleneck**: Central node becomes overwhelmed as agent count increases.
* **Reduced Autonomy**: Worker agents cannot independently adapt to localized emergencies.

---

## 5. Summary & Transition

Centralized systems provide clean oversight but suffer from single-point bottlenecks.

In **Module 07**, we explore **Decentralized Architecture**, where agents operate autonomously via peer-to-peer coordination.

---

[← Previous Module: 05. Perception, Action, Reasoning & Learning](05_mas_perception_action_reasoning_and_learning.md) | [Master Navigation Summary](summary.md) | [Next Module: 07. Decentralized MAS Architecture →](07_decentralized_mas_architecture.md)
