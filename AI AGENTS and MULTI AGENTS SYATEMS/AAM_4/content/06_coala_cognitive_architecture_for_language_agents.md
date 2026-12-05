# 06. Cognitive Architectures for Language Agents (CoALA)

[← Previous Module: 05. Layered (Hybrid) Architectures](05_layered_hybrid_architectures.md) | [Master Navigation Summary](summary.md) | [Next Module: 07. Design Pattern 1: Planning & Search →](07_design_pattern_1_planning_and_search.md)

---

## 1. Overview of CoALA

**Cognitive Architectures for Language Agents (CoALA)** is an architectural framework designed to organize existing language agents and guide the development of new ones. CoALA positions the Large Language Model (LLM) as the core cognitive engine of a larger, human-brain-inspired architecture.

Rather than bolting an LLM onto legacy robotic frameworks, CoALA asks: *"If an LLM is at the center of an agent, how do we build memory, action spaces, and decision-making around it?"*

```
               ┌─────────────────────────────────────────────────┐
               │              DECISION-MAKING LOOP               │
               │         Propose  ───► Evaluate ───► Select      │
               └────────────────────────┬────────────────────────┘
                                        │
                                        ▼
      ┌─────────────────────────────────┴─────────────────────────────────┐
      │                                LLM                                │
      └──────────────┬───────────────────────────────────┬────────────────┘
                     │                                   │
                     ▼                                   ▼
      ┌──────────────────────────────┐   ┌──────────────────────────────┐
      │        MEMORY MODULES        │   │         ACTION SPACE         │
      ├──────────────────────────────┤   ├──────────────────────────────┤
      │ • Working Memory (Context)   │   │ • External Actions:          │
      │ • Episodic Memory (History)  │   │   - Physical, Dialogue, Web  │
      │ • Semantic Memory (Facts)    │   │ • Internal Actions:          │
      │ • Procedural Memory (Tools)  │   │   - Retrieve, Reason, Learn  │
      └──────────────────────────────┘   └──────────────────────────────┘
```

---

## 2. Pillar 1: The Four Memory Modules

CoALA organizes agent memory into four distinct cognitive modules:

1. **Working Memory**: The agent’s "conscious mind," holding current prompt inputs, active goals, and recently retrieved context. It is temporary and continuously updated.
2. **Episodic Memory**: A historical diary of past experiences, user interactions, and previous agent execution logs, allowing the agent to learn from past mistakes.
3. **Semantic Memory**: An encyclopedia of general facts and world knowledge, combining pre-trained LLM weights with external vector databases (RAG).
4. **Procedural Memory**: "How-to" knowledge for executing actions. This includes both implicit skill weights in the LLM and explicit executable tools/code functions.

---

## 3. Pillar 2: The Action Space (External vs. Internal)

CoALA structures the agent's capabilities into two distinct action categories:

### External Actions (Grounding)
Actions that interact with the world outside the agent's mind:
* **Physical Environments**: Translation of text directives into robotic actuator movements.
* **Human Dialogue**: Conversational interactions, clarification questions, and feedback collection.
* **Digital Environments**: Calling external APIs, web browsing, databases, and code execution.

### Internal Actions (Managing Its Own Mind)
Mental operations performed directly on the agent's internal memory:
* **Retrieval (Read)**: Recalling relevant context from Episodic or Semantic memory into Working Memory.
* **Reasoning (Process)**: Transforming Working Memory state through LLM deliberation (summarizing, planning, decomposing).
* **Learning (Write)**: Writing new experience logs into Episodic Memory, new facts into Semantic Memory, or new tool definitions into Procedural Memory.

---

## 4. Pillar 3: Decision Making (Propose-Evaluate-Select)

CoALA agents make decisions through a continuous cognitive loop analogous to a chess player contemplating candidate moves:

1. **Propose**: The agent generates one or more potential candidate actions.
2. **Evaluate**: The agent assesses the expected outcome or utility of each candidate action (often using internal LLM simulation).
3. **Select**: The agent chooses the best action based on evaluation scores and executes it.

---

## 5. Evolutionary Ladder of Agent Architectures

The development of agent architectures forms a logical ladder where each design evolved to solve the limitations of previous paradigms:

```
┌────────────────────────────────────────────────────────────────────────┐
│ 5. CoALA (Cognitive LLM Architecture): Native memory + LLM cognition │
├────────────────────────────────────────────────────────────────────────┤
│ 4. Layered Hybrid: Explicit coordination between speed & strategy    │
├────────────────────────────────────────────────────────────────────────┤
│ 3. BDI Architecture: Goal-driven mental states (Belief/Desire/Intent) │
├────────────────────────────────────────────────────────────────────────┤
│ 2. Reactive Architecture: Instant reflex, direct stimulus -> action   │
├────────────────────────────────────────────────────────────────────────┤
│ 1. Deliberative Architecture: Symbolic logic, formal state search      │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Master Architectural Comparison Matrix

| Architecture | Best For | Implementation Complexity | Performance & Latency | Adaptability |
| :--- | :--- | :--- | :--- | :--- |
| **Deliberative (Symbolic)** | Closed, structured environments (e.g. chess, scheduling). | **High** (Needs explicit state space & rule modeling). | **Low-Medium** (Slowed by full graph searches). | **Low** (Struggles with dynamic uncertainty). |
| **Reactive** | Real-time safety, obstacle avoidance, hardware reflexes. | **Low** (Simple hardcoded rules/reflexes). | **High** (Sub-millisecond direct response). | **Low** (Cannot adapt to new un-programmed goals). |
| **BDI** | Goal-driven multi-tasking (rescue robots, assistants). | **Medium-High** (Requires mental state & plan libraries). | **Medium** (Faster than deliberative, slower than reactive). | **Medium** (Adapts within bounds of plan library). |
| **Layered Hybrid** | Systems needing both strategy & reflexes (self-driving cars). | **High** (Needs multi-layer orchestration). | **High** (Balances instant reflexes with planning). | **High** (Handles short-term shifts and long-term goals). |
| **CoALA (LLM Cognitive)** | Complex, open-ended tasks (research agents, coders). | **Variable** (Managed by LLM + memory modules). | **Medium-High** (Depends on LLM inference speed). | **Very High** (Dynamically adapts to novel tasks). |

---

## 7. Summary & Transition

Architectures provide the global blueprint for how an agent's mind and body are structured. However, within any architecture, developers encounter recurring operational problems (e.g. how to handle tools, how to avoid hallucination, how to self-correct).

This leads directly into **Design Patterns**—reusable, practical strategies implemented inside an architectural blueprint.

---

[← Previous Module: 05. Layered (Hybrid) Architectures](05_layered_hybrid_architectures.md) | [Master Navigation Summary](summary.md) | [Next Module: 07. Design Pattern 1: Planning & Search →](07_design_pattern_1_planning_and_search.md)
