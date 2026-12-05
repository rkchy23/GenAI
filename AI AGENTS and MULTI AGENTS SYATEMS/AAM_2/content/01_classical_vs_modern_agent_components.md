# Submodule 01: Classical vs. Modern Agent Components

## Objective
By the end of this submodule, you will be able to:
1. Explain the historical evolution of AI agent component design from classical cognitive architectures to modern Large Language Model (LLM)-based systems.
2. Articulate the **6 Classical Components** of AI agents (Perception, Memory, Planning, Reasoning, Communication, Interaction).
3. Explain how modern systems consolidate these into **4 Practical Pillars** (Perception, Memory, Planning, Tools/Actions).
4. Identify how LLMs natively integrate reasoning and communication into token generation.

---

## 1. The Classical AI Agent Architecture (The 6 Components)

For decades, AI researchers modeled intelligent agents by mirroring the human mind. Classical AI frameworks (such as SOAR, ACT-R, and BDI - Belief-Desire-Intention architectures) dissected cognitive processing into six distinct, fine-grained modules.

```mermaid
graph TD
    subgraph Environment ["External World / Environment"]
        E[Environment State]
    end

    subgraph ClassicalMind ["Classical AI Agent Mind"]
        P[1. Perception] --> M[2. Memory]
        P --> R[4. Reasoning]
        M <--> R
        R --> PL[3. Planning]
        PL --> C[5. Communication]
        PL --> I[6. Interaction]
    end

    E -->|Raw Sensors/Feeds| P
    C -->|Messages to User/Agents| E
    I -->|Actuator Signals| E
```

### Deep Dive into the 6 Classical Components

1. **Perception**:
   * *Definition*: The mechanism by which an agent senses, extracts, and structures signals from its physical or digital environment.
   * *Role*: Converts raw unstructured noise (light, sound waves, network packets) into internal state representations.
   * *Example*: A computer vision module in an autonomous vehicle detecting lane boundaries and pedestrian bounding boxes.

2. **Memory**:
   * *Definition*: Structured persistence mechanisms for storing facts, world models, past states, and episode logs.
   * *Role*: Enables historical continuity, preventing the agent from evaluating every percept in total isolation.
   * *Example*: A robot storing a grid map of visited locations to prevent infinite loop exploration.

3. **Planning**:
   * *Definition*: The algorithmic determination of a multi-step sequence of actions leading from the current state to a target goal state.
   * *Role*: Provides strategic lookahead, enabling proactive long-term behavior rather than immediate reactive bursts.
   * *Example*: A $A^*$ pathfinding algorithm calculating the shortest trajectory for a delivery drone.

4. **Reasoning**:
   * *Definition*: Logical deduction, inference, hypothesis testing, and decision evaluation over facts and rules.
   * *Role*: Evaluates trade-offs, verifies constraints, and selects optimal actions among candidates.
   * *Example*: An expert system evaluating a medical rule tree (`IF fever AND rash THEN infer measles`).

5. **Communication**:
   * *Definition*: Information exchange protocols for transmitting intent, querying context, or coordinating with humans or peer agents.
   * *Role*: Transitions an isolated system into a collaborative entity.
   * *Example*: A multi-agent robot swarm transmitting position vectors over Wi-Fi to coordinate search grid assignments.

6. **Interaction**:
   * *Definition*: Physical or digital execution of commands via actuators that directly alter the environment.
   * *Role*: Converts cognitive decisions into real-world impact.
   * *Example*: A robotic arm applying 5 Newtons of torque to tighten a bolt on an assembly line.

---

## 2. The Modern Paradigm: 4 Practical Pillars of LLM Agents

While the 6 classical components remain theoretically rigorous, building software against six separate hand-engineered modules created immense maintenance overhead and brittle handoffs. 

The advent of Large Language Models (LLMs) fundamentally transformed agent design. Because an LLM is natively trained on vast human reasoning and textual interaction data, it **natively absorbs reasoning and communication** into its core auto-regressive generation process.

Engineers building modern LLM agents (using frameworks like LangChain, LlamaIndex, or CrewAI) condense the system into **4 Practical Pillars**:

```mermaid
flowchart LR
    subgraph ModernLLMAgent ["Modern LLM-Based Agent"]
        direction TB
        P1["1. Perception (Inputs/Outputs)<br/>• NLU & Entity Recognition<br/>• Vision, Audio, Structured Data"]
        P2["2. Memory<br/>• Short-Term (Context Window)<br/>• Long-Term (Vector DB & RAG)"]
        P3["3. Planning<br/>• Sub-goal Decomposition<br/>• ReAct Reasoning Loop"]
        P4["4. Tools / Actions<br/>• Function Calling & APIs<br/>• Web Search & Code Execution"]

        P1 --> P2
        P2 --> P3
        P3 --> P4
        P4 -->|Observations| P2
    end
```

### How the 6 Components Fold into the 4 Pillars

| Classical Component | Modern LLM Pillar | Why the Integration Works in Modern AI |
| :--- | :--- | :--- |
| **Perception** | **Pillar 1: Perception** | Multimodal LLMs (e.g., GPT-4o, Gemini 1.5) natively process text, vision, and audio into unified embeddings. |
| **Memory** | **Pillar 2: Memory** | Context windows serve as short-term working memory, while Vector Databases (RAG) provide persistent long-term memory. |
| **Planning** | **Pillar 3: Planning** | LLMs perform zero-shot and few-shot task decomposition (e.g., ReAct, Plan-and-Solve) natively via prompt engineering. |
| **Reasoning** | *Folded into Planning & LLM Core* | In-context reasoning (Chain-of-Thought) occurs directly inside the transformer's attention layers during generation. |
| **Communication** | *Folded into Perception & Tools* | Text generation is natural communication by default; structured APIs handle system-to-system messaging. |
| **Interaction** | **Pillar 4: Tools / Actions** | Function calling and tool wrappers execute code, call REST APIs, query SQL DBs, and manipulate external applications. |

---

## 3. Comparison Matrix: Classical vs. Modern Architectures

| Feature / Dimension | Classical AI Agent | Modern LLM-Based AI Agent |
| :--- | :--- | :--- |
| **Primary Engine** | Symbolic rules, state machines, search algorithms ($A^*$, Minimax). | Transformer-based Large Language Model (e.g., Gemini, GPT-4). |
| **Component Granularity** | 6 rigid, isolated modules (Perception, Memory, Planning, Reasoning, Comm, Interaction). | 4 flexible pillars (Perception, Memory, Planning, Tools/Actions). |
| **Reasoning Mechanism** | Formal logic inference engines, first-order predicate calculus. | In-context learning, Chain-of-Thought (CoT), transformer attention. |
| **Knowledge Storage** | Hardcoded relational DBs, ontology graphs, frame systems. | Context window (working memory) + Vector DB Embeddings (RAG). |
| **Flexibility to New Domains** | Low — requires complete re-engineering of rules and ontologies. | High — generalizable reasoning via natural language prompts and tools. |
| **Tool Execution** | Hardwired robotic actuators or explicit software drivers. | Dynamic JSON function-calling schema parsed by runtime orchestrators. |

---

## 4. Key Takeaways

1. **Evolution of Design**: Classical AI focused on replicating individual human cognitive units (6 components). Modern AI streamlines implementation around 4 functional pillars.
2. **LLM as the Reasoning Engine**: The LLM naturally unifies reasoning, language generation, and zero-shot decision-making, reducing the need for separate symbolic reasoning engines.
3. **Pillars as Engineering Building Blocks**: Understanding Perception, Memory, Planning, and Tools provides the essential blueprint for constructing modern, production-grade AI agents.

---

## Next Steps
Proceed to **[Submodule 02: PEAS Framework and Agent Architectures](02_peas_framework_agent_architectures.md)** to learn how to formalize agent specifications using Performance measures, Environment definitions, Actuator choices, and Sensor configurations.
