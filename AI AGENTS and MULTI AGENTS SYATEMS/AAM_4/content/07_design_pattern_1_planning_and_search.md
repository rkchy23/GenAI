# 07. Design Pattern 1: Planning & Search

[← Previous Module: 06. CoALA: Cognitive Architecture](06_coala_cognitive_architecture_for_language_agents.md) | [Master Navigation Summary](summary.md) | [Next Module: 08. Design Pattern 2: ReAct & Agent Comparison →](08_design_pattern_2_react_and_agent_comparison.md)

---

## 1. Architecture vs. Design Patterns

While **Architecture** defines the overall structural blueprint of an AI agent (e.g. city plan or house style), **Design Patterns** represent reusable, micro-level strategies used to solve specific recurring problems within that architecture (e.g. cross-ventilation strategies, roof trusses, or kitchen work triangles).

```
┌─────────────────────────────────────────────────────────┐
│                     ARCHITECTURE                        │
│            (The City Plan / House Blueprint)            │
└────────────────────────────┬────────────────────────────┘
                             │  contains
                             ▼
┌─────────────────────────────────────────────────────────┐
│                   DESIGN PATTERNS                       │
│  • Planning & Search   • ReAct Loop                     │
│  • Tool Integration    • Reflection & Self-Correction   │
└─────────────────────────────────────────────────────────┘
```

Design patterns bring structure, reduce hallucination, and establish standardized reasoning steps for LLM-based systems.

---

## 2. Overview of the Planning Design Pattern

The **Planning Pattern** requires the AI model to construct a complete, step-by-step blueprint to solve a problem *before* taking any significant execution action.

> **Analogy**: A master chef meticulously writing down every step of a complex recipe before turning on the stove.

```
┌─────────────────┐     ┌─────────────────────┐     ┌──────────────────┐
│  USER REQUEST   │ ──► │  PLAN GENERATION    │ ──► │ STEP EXECUTION   │
│                 │     │  (Decomposition)    │     │ (Linear Sequence)│
└─────────────────┘     └─────────────────────┘     └──────────────────┘
                                                              │
                                                              ▼
                                                    ┌──────────────────┐
                                                    │    REPLANNING    │
                                                    │ (On step failure)│
                                                    └──────────────────┘
```

---

## 3. Four Core Components of Planning

1. **World Model**: The agent's internal state representation of its environment and self.
2. **Goals**: Clear specification of the target state.
3. **Actions**: Set of permitted functions, bounded by preconditions (what must be true before execution) and effects (how the world changes after execution).
4. **Planner**: The reasoning engine that computes a valid path from initial state to goal state.

---

## 4. Execution Mechanics & Search Algorithms

### 1. Task Decomposition
When given a complex prompt (e.g., *"Summarize the key arguments in the last three research papers by Dr. Geoffrey Hinton on capsule networks"*), the model first breaks down the goal into an ordered sequence of sub-tasks:
* **Step 1**: Identify the 3 most recent papers on capsule networks by Hinton.
* **Step 2**: Read abstract & conclusion of Paper 1.
* **Step 3**: Read abstract & conclusion of Paper 2 and compare with Paper 1.
* **Step 4**: Read abstract & conclusion of Paper 3.
* **Step 5**: Synthesize progression into a final report.

### 2. Search Methodologies
* **State-Space Search**: Graph traversal algorithms (like $A^*$ search) moving step-by-step from the initial state to the target state.
* **Plan-Space Search**: Starts with an abstract macro-plan and iteratively refines sub-actions to resolve conflicts.
* **Replanning**: If an action fails (e.g. an API endpoint is down), the agent updates its world model and invokes the planner from the new observed state.

---

## 5. Strengths & Weaknesses of the Planning Pattern

### Strengths
* **Structured & Predictable**: The complete sequence is visible before execution starts.
* **Optimal for Deterministic Tasks**: Reduces unnecessary API calls when steps are static.
* **Error Prevention**: Catches logical dead-ends during the upfront planning phase.

### Weaknesses
* **Rigid & Brittle**: If an early step fails or returns unexpected data, the entire static plan can be invalidated.
* **Analysis Paralysis**: Spends heavy computational effort planning in dynamic environments where conditions rapidly change.

---

## 6. Summary & Transition

The Classical Planning pattern excels when environments are predictable and steps are fixed. However, in open-ended real-world applications where information is incomplete, rigid upfront planning falls short.

This led to **Design Pattern 2: ReAct (Reasoning and Acting)**, where planning and execution are interleaved in a dynamic loop.

---

[← Previous Module: 06. CoALA: Cognitive Architecture](06_coala_cognitive_architecture_for_language_agents.md) | [Master Navigation Summary](summary.md) | [Next Module: 08. Design Pattern 2: ReAct & Agent Comparison →](08_design_pattern_2_react_and_agent_comparison.md)
