# 09. Design Patterns 3 & 4: Tool Use & Reflection

[← Previous Module: 08. Design Pattern 2: ReAct & Agent Comparison](08_design_pattern_2_react_and_agent_comparison.md) | [Master Navigation Summary](summary.md) | [Next Module: 10. Summary & Master Architecture Matrix →](10_summary_best_practices_and_master_architecture_matrix.md)

---

## 1. Design Pattern 3: Tool Use

While reasoning frameworks (Planning, ReAct) act as the agent's brain, **Tool Use** provides the hands and eyes to interact with external environments.

LLMs are bound by static training data and struggle with exact math or live information. Tools bridge this gap by enabling models to execute external code, query databases, and consume real-time web APIs.

```
┌────────────────────────────────────────────────────────────────────────┐
│                        TOOL INTEGRATION CYCLE                          │
├────────────────────────────────────────────────────────────────────────┤
│ 1. Tool Availability : Define tool schema (name, description, schema).│
│ 2. Tool Selection    : Model detects knowledge gap & selects tool.     │
│ 3. Execution & Obs   : External system executes API & feeds output back.│
└────────────────────────────────────────────────────────────────────────┘
```

### Tool Use in Planning vs. ReAct

#### In Planning (Top-Down Execution)
Tools are atomic functions with defined preconditions and effects. The planner arranges a static chain of tool calls upfront. If a tool call fails, the entire sequence breaks, requiring replanning.

* **Example (Sequential Chain)**:
  1. `get_city_coordinates("Paris")`
  2. `get_weather_by_coords(coords)`

#### In ReAct (Dynamic Feedback)
Tool calls occur dynamically during the `Action` phase of the ReAct loop. The output of each tool call immediately informs the next `Thought`.

* **Example (ReAct Execution)**:
  1. `Thought`: "I need to check the weather in Paris."
  2. `Action`: `web_search("current weather in Paris")`
  3. `Observation`: "15°C, raining."
  4. `Thought`: "I now have the answer."
  5. `Action`: `Final Answer: Paris is 15°C with rain.`

---

## 2. Design Pattern 4: Reflection & Self-Correction

**Reflection** is a meta-cognitive pattern where an agent critically evaluates its own past outputs, identifies flaws, and iteratively refines its reasoning.

> **Analogy**: An author writing an initial draft and then wearing an editor's hat to mark up errors before publishing.

```
┌─────────────────┐     ┌─────────────────────┐     ┌──────────────────┐
│  INITIAL DRAFT  │ ──► │  CRITIC EVALUATION  │ ──► │     REFINED      │
│  / ATTEMPT LOG  │     │  (Reflexion Prompt) │     │    GENERATION    │
└─────────────────┘     └─────────────────────┘     └──────────────────┘
                                                              │
                                                              ▼
                                                    ┌──────────────────┐
                                                    │ SAVE TO MEMORY   │
                                                    │ (Lessons Learned)│
                                                    └──────────────────┘
```

---

## 3. The Four-Step Learning Cycle

1. **Step 1: Execution ("Just Do It")**: The agent attempts the task, creating a detailed execution log of all thoughts, actions, and observations.
2. **Step 2: Evaluation ("The Review Session")**: A secondary prompt or critic model reviews the log to identify logical errors, hallucinations, or inefficient steps.
3. **Step 3: Refinement ("The Study Plan")**: The agent constructs actionable "Lessons Learned" and formulates a revised strategy.
4. **Step 4: Integration ("Saving to Memory")**: The lessons are written to long-term Episodic memory so future attempts avoid repeating mistakes.

---

## 4. Reflection in Action: Real-World Example

* **Task**: *"Explain gravity to a five-year-old."*
* **Initial LLM Generation**:
  > *"Gravity is a fundamental interaction of nature that causes mutual attraction between all things with mass. It is described by Einstein's theory of general relativity..."*
* **Reflection (Critic Prompt)**:
  > *"Review this explanation. Is it appropriate for a five-year-old?"*
* **Critique**:
  > *"This explanation is far too complex. Terms like 'general relativity' and 'curvature of spacetime' fail the target audience requirement."*
* **Refined Generation**:
  > *"Imagine the world is a big bouncy trampoline, and you sit on it like a heavy bowling ball! You make a big dip in the middle. When you roll a little marble nearby, it rolls down into your dip. Gravity is that invisible dip keeping everything on the ground!"*

---

## 5. Reflection Across Agent Architectures

* **BDI Architecture**: Maps to the re-evaluation phase when an intention plan fails.
* **Layered Hybrid**: Performed by the top Deliberative layer analyzing the performance logs of lower behavioral layers.
* **CoALA / LLM Agents**: Implemented as **Reflexion** or **Self-RAG** loops, transforming single-pass inference into iterative self-improvement.

---

## 6. Summary & Transition

Combining Planning/ReAct for reasoning, Tools for action, and Reflection for self-correction creates robust, enterprise-grade AI agents.

Next, we review **Module 10** for the master synthesis and overall best practices matrix.

---

[← Previous Module: 08. Design Pattern 2: ReAct & Agent Comparison](08_design_pattern_2_react_and_agent_comparison.md) | [Master Navigation Summary](summary.md) | [Next Module: 10. Summary & Master Architecture Matrix →](10_summary_best_practices_and_master_architecture_matrix.md)
