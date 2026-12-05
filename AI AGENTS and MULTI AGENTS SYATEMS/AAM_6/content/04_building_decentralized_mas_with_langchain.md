# 04. Building Decentralized MAS with LangChain

[← Previous Module: 03. Building Centralized MAS](03_building_centralized_mas_with_langchain.md) | [Master Navigation Summary](summary.md) | [Next Module: 05. Building Hybrid MAS & Pattern Mapping →](05_building_hybrid_mas_and_pattern_mapping.md)

---

## 1. Scenario: Decentralized Peer-to-Peer Support System

In a **Decentralized MAS**, there is no central orchestrator. Any agent can receive the initial query, evaluate if it has the domain knowledge to answer, and forward it to a peer agent if necessary.

```
┌─────────────────┐       Peer Forwarding       ┌─────────────────┐
│  Product Agent  │ ──────────────────────────► │  Policy Agent   │
└─────────────────┘                             └─────────────────┘
```

---

## 2. Design Pattern Realization: Peer / Swarm

* **No Central Manager**: Agents evaluate queries independently based on prompt rules.
* **Peer Communication Loop**:
  1. Customer query hits `Product Agent`.
  2. `Product Agent` checks if query pertains to product specs.
  3. If query is about return policies, `Product Agent` forwards payload directly to `Policy Agent`.
  4. `Policy Agent` executes and returns response directly to the user.

---

## 3. Benefits & Trade-offs

* **Benefits**: Highly resilient, no central point of failure, agents can scale independently.
* **Trade-offs**: Harder to debug, risk of infinite forwarding loops if prompt criteria overlap.

---

## 4. Summary & Transition

Decentralized peer systems provide flexibility but increase coordination complexity.

In **Module 05**, we combine centralized routing with peer collaboration in **Hybrid MAS** and summarize pattern mapping.

---

[← Previous Module: 03. Building Centralized MAS](03_building_centralized_mas_with_langchain.md) | [Master Navigation Summary](summary.md) | [Next Module: 05. Building Hybrid MAS & Pattern Mapping →](05_building_hybrid_mas_and_pattern_mapping.md)
