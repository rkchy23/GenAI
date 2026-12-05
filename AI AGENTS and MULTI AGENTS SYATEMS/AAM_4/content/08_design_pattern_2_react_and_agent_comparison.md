# 08. Design Pattern 2: ReAct & Agent Comparison

[← Previous Module: 07. Design Pattern 1: Planning & Search](07_design_pattern_1_planning_and_search.md) | [Master Navigation Summary](summary.md) | [Next Module: 09. Design Patterns 3 & 4: Tool Use & Reflection →](09_design_patterns_3_and_4_tool_use_and_reflection.md)

---

## 1. Overview of the ReAct Paradigm

The **ReAct (Reasoning and Acting)** design pattern is a fundamental breakthrough in LLM agent design. Instead of generating a full static plan upfront, ReAct interleaves verbal reasoning (**Thought**) with tool invocations (**Action**) and environment feedback (**Observation**).

> **Core Philosophy**: *"Think out loud, act, observe the outcome, and refine the next step."*

```
     ┌─────────────────────────────────────────────────────────┐
     │                       USER PROMPT                       │
     └────────────────────────────┬────────────────────────────┘
                                  │
                                  ▼
                     ┌─────────────────────────┐
                     │         THOUGHT         │ (LLM Verbal Reasoning)
                     └────────────┬────────────┘
                                  │
                                  ▼
                     ┌─────────────────────────┐
                     │         ACTION          │ (Tool Invocation Command)
                     └────────────┬────────────┘
                                  │
                                  ▼
                     ┌─────────────────────────┐
                     │       OBSERVATION       │ (Environment / API Feedback)
                     └────────────┬────────────┘
                                  │
                                  └────────► Loop until Goal Reached
```

---

## 2. The Anatomy of the ReAct Loop

1. **Thought**: The LLM's explicit verbal monologue. It performs task decomposition, self-correction, and determines which tool is needed next.
2. **Action**: The model outputs a structured tool invocation (e.g. `web_search(query="latest GDP of Japan")`).
3. **Observation**: The external environment executes the tool and feeds the result back into the prompt context for the next cycle.

### Why ReAct is a Game-Changer
* **Combats Hallucination**: Grounds LLM responses in real-time, external facts retrieved during execution.
* **Enables Multi-Step Problem Solving**: Operates like verbal Chain-of-Thought (CoT), decomposing complex queries into manageable intermediate steps.

### Challenges & Drawbacks
* **Latency & Cost**: Multiple LLM inference calls increase round-trip execution times and API fees.
* **Prompt Brittleness**: Heavily dependent on structured system prompt compliance.
* **Cascading Errors**: A failed tool parsing step or erroneous observation can derail subsequent steps.

---

## 3. Planning Pattern vs. ReAct Pattern Comparison

| Feature | Classical Planning Pattern | ReAct Pattern |
| :--- | :--- | :--- |
| **Core Idea** | Think first, then act. Complete upfront blueprint. | Think, act, observe, think again. Dynamic loop. |
| **Execution Style** | Fixed linear sequence. | Iterative, adaptive steps. |
| **Adaptability** | Brittle in changing environments. | Highly robust; course-corrects on tool failures. |
| **Computational Profile** | Heavy upfront planning cost (analysis paralysis). | Incremental per-step inference cost. |
| **Implementation** | Symbolic state solvers / search algorithms. | LLM orchestrator with prompt-based tool calling. |
| **Output** | Pre-computed static action list. | Emergent Thought-Action-Observation trace log. |

### When to Use Which
* **Use Planning**: When environments are static, deterministic, and optimal path efficiency is critical (e.g., assembly line robotics, closed-world logistics).
* **Use ReAct**: When environments are dynamic, open-ended, and require real-time API feedback or web research.

---

## 4. ReAct Agents vs. Reactive Agents

It is crucial not to confuse **Reactive Agents** (from Module 03) with **ReAct Agents**:

```
REACTIVE AGENT (Subsumption / Reflex):
[ Sensor Stimulus ] ──────────────► [ Direct Hardcoded Action ] (No Thought, Stateless)

ReAct AGENT (LLM Cognitive Loop):
[ User Query ] ──► [ Thought ] ──► [ Action / Tool ] ──► [ Observation ] ──► [ Next Thought ]
```

| Feature | Reactive Agent (Reflexive) | ReAct Agent (Cognitive) |
| :--- | :--- | :--- |
| **Core Principle** | Reflexive: `Sense -> Act` | Iterative: `Thought -> Action -> Observation` |
| **Cognitive Ability** | None (No reasoning or planning). | High (LLM-driven natural language reasoning). |
| **Memory State** | Stateless. | Maintains working memory & tool observation history. |
| **Target Domain** | Predictable, high-speed physical tasks (e.g. thermostats, collision avoidance). | Dynamic, complex digital tasks (e.g. research bots, AI customer support). |
| **Flexibility** | Rigid; bound by hardcoded rules. | Highly adaptable; handles unseen inputs on the fly. |

---

## 5. Summary & Transition

ReAct provides the dynamic reasoning framework for modern language agents. However, reasoning alone is insufficient without hands to act on the world and a mechanism to self-correct.

This leads directly into **Design Pattern 3: Tool Use** and **Design Pattern 4: Reflection**.

---

[← Previous Module: 07. Design Pattern 1: Planning & Search](07_design_pattern_1_planning_and_search.md) | [Master Navigation Summary](summary.md) | [Next Module: 09. Design Patterns 3 & 4: Tool Use & Reflection →](09_design_patterns_3_and_4_tool_use_and_reflection.md)
