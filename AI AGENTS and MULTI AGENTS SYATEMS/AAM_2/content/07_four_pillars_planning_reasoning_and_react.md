# Submodule 07: Four Pillars — Planning, Reasoning, & ReAct

## Objective
By the end of this submodule, you will be able to:
1. Explain **Pillar 3 (Planning)** as the executive control center of AI agents.
2. Deconstruct high-level goals into step-by-step sub-task trees.
3. Master the **ReAct (Reason + Act + Observe)** framework loop.
4. Compare advanced reasoning patterns (**Chain-of-Thought**, **Plan-and-Solve**, **Tree-of-Thoughts**).

---

## 1. Planning: The Executive Function

**Planning** is the agent's ability to think, reason, and decompose large, ambiguous goals into concrete, executable sub-tasks. If tools are the agent's hands and memory is its notebook, planning is its brain's frontal lobe.

```mermaid
graph TD
    Goal["High-Level Goal:<br/>'Find a good Italian restaurant for dinner tonight and book a table'"]
    
    Goal --> Decomp["Sub-Task Decomposition Engine"]
    
    Decomp --> T1["Sub-task 1: Identify user current location"]
    Decomp --> T2["Sub-task 2: Search for highly-rated Italian restaurants nearby"]
    Decomp --> T3["Sub-task 3: Filter results by rating, price, and open table availability"]
    Decomp --> T4["Sub-task 4: Present top 3 curated options to user"]
    Decomp --> T5["Sub-task 5: Receive user selection"]
    Decomp --> T6["Sub-task 6: Execute table booking via reservation API"]
```

---

## 2. The ReAct Framework (Reason + Act + Observe)

The seminal framework powering modern agent planning is **ReAct** (Yao et al., 2022). It combines **Reasoning** (Chain-of-Thought inner monologue) with **Action** execution in an iterative feedback loop.

```mermaid
stateDiagram-v2
    [*] --> Thought: Receive Goal Prompt
    
    state ReActLoop {
        Thought: 1. THOUGHT (Reasoning)<br/>'What do I need to do next?'
        Action: 2. ACTION (Tool Call)<br/>Execute specific API/Function
        Observation: 3. OBSERVATION (Perception)<br/>Inspect tool output result
        
        Thought --> Action: Select Tool & Args
        Action --> Observation: Execute Function
        Observation --> Thought: Feed output into Scratchpad
    }

    Thought --> Finish: Goal Achieved!
    Finish --> [*]: Output Final Response
```

### Trace of a ReAct Loop Execution

```text
USER GOAL: "What is the age difference between Elon Musk and Sundar Pichai?"

THOUGHT 1: I need to find the birth date of Elon Musk first.
ACTION 1: web_search(query="Elon Musk birth date")
OBSERVATION 1: Elon Musk was born on June 28, 1971.

THOUGHT 2: Now I need to find the birth date of Sundar Pichai.
ACTION 2: web_search(query="Sundar Pichai birth date")
OBSERVATION 2: Sundar Pichai was born on June 10, 1972.

THOUGHT 3: Elon Musk was born in June 1971. Sundar Pichai was born in June 1972. 
           1972 - 1971 = 1 year. I have enough information.
FINAL ANSWER: Elon Musk is approximately 1 year older than Sundar Pichai.
```

---

## 3. Reasoning Strategies Comparison

```mermaid
graph TD
    subgraph CoT ["Chain-of-Thought (CoT)"]
        CoT1["Step 1 -> Step 2 -> Step 3 -> Answer"]
    end

    subgraph ReAct ["ReAct Framework"]
        R1["Think -> Act -> Observe -> Think -> Act -> Observe -> Answer"]
    end

    subgraph ToT ["Tree of Thoughts (ToT)"]
        T_Root["Root Goal"] --> B1["Branch A (Option 1)"]
        T_Root --> B2["Branch B (Option 2)"]
        B1 --> B1_1["Evaluate Strategy A1"]
        B2 --> B2_1["Evaluate Strategy B1"]
    end
```

### Taxonomy of Reasoning Frameworks

| Framework | Core Mechanism | Best Used For |
| :--- | :--- | :--- |
| **Chain-of-Thought (CoT)** | Linear step-by-step text generation without tool access. | Math word problems, pure logical deduction. |
| **ReAct** | Interleaved reasoning thoughts and external tool action calls. | Multi-step web search, API orchestration, dynamic workflows. |
| **Plan-and-Solve** | Explicitly generates the full plan up front before executing any step. | Structured sequential tasks with minimal mid-step uncertainty. |
| **Tree of Thoughts (ToT)** | Explores multiple reasoning branches simultaneously using search ($A^*$, DFS, BFS). | Complex puzzle solving, architectural design, creative writing. |

---

## 4. Self-Correction & Dynamic Replanning

A key strength of ReAct planning is its ability to handle tool failures dynamically:

```mermaid
flowchart TD
    T["THOUGHT: Search flight via API A"] --> A["ACTION: call_flight_api_A()"]
    A --> O["OBSERVATION: Error 503 Service Unavailable"]
    
    O --> RePlan["THOUGHT: API A failed. I will fallback to API B."]
    RePlan --> FallbackAct["ACTION: call_flight_api_B()"]
    FallbackAct --> SuccessObs["OBSERVATION: Flight list retrieved successfully!"]
```

---

## 5. Key Takeaways

1. **Planning is Step Decomposition**: Complex tasks require breaking down monolithic prompts into ordered sub-goals.
2. **ReAct is the Core Loop**: The Thought $\rightarrow$ Action $\rightarrow$ Observation cycle provides dynamic, tool-aware problem solving.
3. **Resilience Through Observation**: Inspecting tool outputs allows the agent to self-correct and replan when steps fail.

---

## Next Steps
Proceed to **[Submodule 08: Four Pillars — Tools, Actions, and Orchestration](08_four_pillars_tools_actions_and_orchestration.md)** to learn how agents execute actions using APIs, JSON schemas, and safety guardrails.
