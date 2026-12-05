# 07. Decentralized MAS Architecture

[← Previous Module: 06. MAS Architectures Overview & Centralized Model](06_mas_architectures_overview_and_centralized_model.md) | [Master Navigation Summary](summary.md) | [Next Module: 08. Hybrid MAS Architecture →](08_hybrid_mas_architecture.md)

---

## 1. Concept of Decentralized Architecture

In a **Decentralized Architecture**, agents operate autonomously without any central controller. Decision-making is completely distributed across peers.

> **Analogy**: An open-source GitHub community where developers select issues independently, communicate directly on pull requests, and collaborate without a central project manager dictating every step.

```
┌─────────────┐    Peer Message    ┌─────────────┐
│   Agent A   │ ◄────────────────► │   Agent B   │
└──────┬──────┘                    └──────┬──────┘
       │                                  │
       │           Peer Message           │
       └──────────────────────────────────┘
```

---

## 2. Six-Step Workflow of Decentralized LLM Chatbots

1. **Observation**: Agent perceives new task input and checks local workload state.
2. **Local Decision**: Agent determines if it can handle the task or delegate to a peer.
3. **Peer Communication**: Agent messages neighboring agents directly to query availability.
4. **Action**: Agent executes assigned sub-task using local LLM reasoning and tools.
5. **Learning**: Agent updates local memory buffer based on task outcome.
6. **Repeat Cycle**: Agent continuously monitors, decides, and executes without waiting for central commands.

---

## 3. Limitations of Decentralized Architecture

1. **Communication Overhead**: Exponential increase in peer-to-peer messages as agent count grows.
2. **Inconsistent Global Knowledge**: Agents act on partial or outdated local observations.
3. **Coordination Complexity & Work Duplication**: Risk of two agents accidentally executing the same task.
4. **Debugging Difficulties**: Emergent behavior traces across dozens of independent logs are hard to audit.
5. **Slower Learning Convergence**: Global optimization takes longer because lessons remain localized.

---

## 4. Summary & Transition

Decentralized architectures eliminate single points of failure but introduce heavy communication overhead and coordination friction.

In **Module 08**, we explore **Hybrid MAS Architecture**, which strategically combines central oversight with peer autonomy.

---

[← Previous Module: 06. MAS Architectures Overview & Centralized Model](06_mas_architectures_overview_and_centralized_model.md) | [Master Navigation Summary](summary.md) | [Next Module: 08. Hybrid MAS Architecture →](08_hybrid_mas_architecture.md)
