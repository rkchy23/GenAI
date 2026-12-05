# 05. Perception, Action, Reasoning & Learning

[← Previous Module: 04. Core Building Blocks of MAS](04_core_building_blocks_of_mas.md) | [Master Navigation Summary](summary.md) | [Next Module: 06. MAS Architectures: Centralized Model →](06_mas_architectures_overview_and_centralized_model.md)

---

## 1. Perception and Action: The Input-Output Loop

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│   PERCEPTION    │ ───►  │    REASONING    │ ───►  │ ACTIONS / TOOLS │
│  (Sense Input)  │       │ (Decision Engine│       │  (Change World) │
└─────────────────┘       └─────────────────┘       └─────────────────┘
         ▲                                                   │
         └───────────────── Environment Loop ────────────────┘
```

### Physical Robots vs. LLM AI Agents
* **Physical Robots**: Camera/sonar perception -> Motor actuator movement.
* **LLM Agents**: Prompt/User query perception -> Tool execution (SQL query, API call, text generation).

---

## 2. Reasoning and Decision-Making in MAS

In MAS, agents cannot act blindly. They must balance **local agent goals** with **global system objectives**:

1. **Understanding the Situation**: Analyzing sensor inputs, memory logs, and peer messages to infer state.
2. **Evaluating Options**: Simulating candidate actions and assessing costs, risks, and benefits.
3. **Making Decisions**: Selecting optimal actions while preventing conflicts with peer agents.

> **Smart City Analogy**: A smart traffic signal senses local congestion, communicates with nearby signals, and dynamically adjusts green-light duration to optimize city-wide traffic flow.

---

## 3. Learning & Adaptation in MAS

Agents improve performance over time through four learning paradigms:

1. **Reinforcement Learning (Trial & Error)**: Agents adjust strategy based on environmental reward/penalty feedback.
2. **Supervised Learning (Guided Learning)**: Agents learn from labeled historical logs.
3. **Unsupervised / Pattern Learning**: Agents detect clusters and anomalies in streaming environment data.
4. **Collaborative Multi-Agent Learning**: Agents share experience buffers to accelerate collective optimization.

---

## 4. Summary & Transition

Now that we understand the internal mechanics of individual agents within a MAS, we explore how multiple agents are structurally organized.

In **Module 06**, we introduce **MAS Architectures** and detail the **Centralized Architecture**.

---

[← Previous Module: 04. Core Building Blocks of MAS](04_core_building_blocks_of_mas.md) | [Master Navigation Summary](summary.md) | [Next Module: 06. MAS Architectures: Centralized Model →](06_mas_architectures_overview_and_centralized_model.md)
