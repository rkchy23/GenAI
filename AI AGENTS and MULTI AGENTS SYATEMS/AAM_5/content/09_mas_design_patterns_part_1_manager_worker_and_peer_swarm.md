# 09. MAS Design Patterns Part 1: Manager/Worker & Peer/Swarm

[← Previous Module: 08. Hybrid MAS Architecture](08_hybrid_mas_architecture.md) | [Master Navigation Summary](summary.md) | [Next Module: 10. MAS Design Patterns Part 2 & Master Synthesis →](10_mas_design_patterns_part_2_federated_teams_and_sequential_pipeline.md)

---

## 1. Design Pattern 1: Manager / Worker Pattern

In the **Manager / Worker Pattern**, a central manager agent coordinates tasks, delegates them to specialized worker agents, and aggregates results.

```
                         ┌─────────────────────────┐
                         │      MANAGER AGENT      │
                         └────────────┬────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        ▼                             ▼                             ▼
┌───────────────┐             ┌───────────────┐             ┌───────────────┐
│ Worker Agent 1│             │ Worker Agent 2│             │ Worker Agent 3│
│   (Returns)   │             │  (Shipping)   │             │   (Billing)   │
└───────────────┘             └───────────────┘             └───────────────┘
```

### Advantages
* Clear task delegation with zero task duplication.
* Efficient utilization of specialized domain workers.
* Centralized oversight for monitoring and error recovery.

### Limitations
* Single point of failure if the manager agent crashes.
* Manager bottleneck under heavy scaling.

---

## 2. Design Pattern 2: Peer / Swarm Pattern

In the **Peer / Swarm Pattern**, all agents are equal peers with no central manager. Group-level **emergent behavior** arises from local interactions and simple rule sets.

```
┌─────────────┐   Local Message   ┌─────────────┐
│ Peer Agent 1│ ◄───────────────► │ Peer Agent 2│
└──────┬──────┘                   └──────┬──────┘
       │                                 │
       │          Local Message          │
       └─────────────────────────────────┘
```

### Real-World LLM Swarm Example: Scientific Literature Analyzer
* Hundreds of specialized LLM agents each analyze a subset of scientific papers.
* Agents share intermediate key findings with neighboring agents to avoid redundant work.
* The overall system produces a comprehensive research report via emergent collaboration.

### Advantages & Limitations
* **Advantages**: Exceptional fault tolerance, infinite horizontal scalability, high local autonomy.
* **Limitations**: Lack of global oversight, potential summary inconsistencies, higher message traffic.

---

## 3. Summary & Transition

Manager/Worker provides top-down structure, while Peer/Swarm provides bottom-up adaptability.

In **Module 10**, we cover **Federated Teams** and **Sequential Pipeline Orchestration** design patterns.

---

[← Previous Module: 08. Hybrid MAS Architecture](08_hybrid_mas_architecture.md) | [Master Navigation Summary](summary.md) | [Next Module: 10. MAS Design Patterns Part 2 & Master Synthesis →](10_mas_design_patterns_part_2_federated_teams_and_sequential_pipeline.md)
