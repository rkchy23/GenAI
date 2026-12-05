# Master Navigation Guide: Building Blocks of AI Agents

Welcome to the comprehensive, modular course material for **Building Blocks of AI Agents** (AAM_2).

This course systematically unpacks classical agent theory (PEAS framework, reflex vs. goal/utility/learning agent types) and maps it directly to modern LLM-based autonomous architectures (Perception, Memory, Planning, Tools, ReAct loops, and Function Calling distinctions).

> [!NOTE]
> The original unified summary text has been preserved as a reference backup in [building_blocks_original.md](building_blocks_original.md).

---

## 📚 Table of Contents & Submodules

### [Module 01: Classical vs. Modern Agent Components](01_classical_vs_modern_agent_components.md)
* The 6 Classical Components (Perception, Memory, Planning, Reasoning, Communication, Interaction).
* Consolidation into the 4 Practical Pillars of LLM Agents (Perception, Memory, Planning, Tools/Actions).
* Comprehensive comparison matrix & architectural shift.

### [Module 02: PEAS Framework & Agent Architectures](02_peas_framework_agent_architectures.md)
* Deep dive into PEAS (**P**erformance Measure, **E**nvironment, **A**ctuators, **S**ensors).
* Real-world scenario matrices: Self-Driving Car, Customer Service Chatbot, Warehouse Robot, Pizza Delivery Agent, Automated Streetlight.
* The 7 Core Environmental Properties (Fully vs. Partially Observable, Deterministic vs. Stochastic, Episodic vs. Sequential, etc.).

### [Module 03: Agent Types — Simple & Model-Based Reflex](03_agent_types_simple_and_model_based_reflex.md)
* Simple Reflex Agents: Condition-action lookup rules, stateless nature, speed, and failure modes.
* Automated Streetlight case study (cloud flicker problem).
* Model-Based Reflex Agents: Internal world state, state transition models, and history context.
* Sun Glare highway driving case study & mapping to LLM context windows / Vector DBs.

### [Module 04: Agent Types — Goal, Utility, & Learning Agents](04_agent_types_goal_utility_and_learning.md)
* Goal-Based Agents: Target state representation, proactive planning modules, and replanning (Courier Robot example).
* Utility-Based Agents: Multi-factor utility functions $U(s)$, handling trade-offs (AI Travel Agent example).
* Learning Agents: The 4 modules (**Critic**, **Learning Element**, **Performance Element**, **Problem Generator**), Super Mario game AI example, RLHF & Self-Refinement.

### [Module 05: Four Pillars — Perception & Multimodal Senses](05_four_pillars_perception_and_multimodal_senses.md)
* Pillar 1 (Perception): Transforming unstructured environmental chaos into structured state schemas.
* Natural Language Understanding (NLU): Intent Detection and Entity Extraction.
* Multimodal Senses: Vision transformers, Audio speech-to-text, Structured CSV/SQL data ingestion.

### [Module 06: Four Pillars — Memory Systems (Short & Long-Term)](06_four_pillars_memory_systems_short_and_long_term.md)
* Pillar 2 (Memory): Providing operational continuity across tasks and sessions.
* Short-Term Memory: LLM context window, working memory, context limits, sliding windows.
* Long-Term Memory: Vector Databases, dense embeddings, Cosine Similarity math, RAG paradigm.
* Cognitive Taxonomy: Episodic, Semantic, and Procedural memory structures.

### [Module 07: Four Pillars — Planning, Reasoning, & ReAct](07_four_pillars_planning_reasoning_and_react.md)
* Pillar 3 (Planning): Decomposing ambiguous high-level goals into executable sub-task trees.
* The ReAct Framework (**Thought $\rightarrow$ Action $\rightarrow$ Observation** loop).
* Reasoning Strategy Comparisons: Chain-of-Thought (CoT), Plan-and-Solve, Tree-of-Thoughts (ToT).
* Dynamic replanning and self-correction upon tool failures.

### [Module 08: Four Pillars — Tools, Actions, & Orchestration](08_four_pillars_tools_actions_and_orchestration.md)
* Pillar 4 (Tools/Actions): Actuators connecting LLMs to digital APIs and external software.
* JSON function schemas, parameter validation, and tool wrappers.
* Role of the Runtime Orchestrator: Intercepting tool call outputs and feeding observations.
* Security Guardrails: Sandboxing, tool whitelisting, rate limiting, Human-in-the-Loop (HITL) approval.

### [Module 09: Function Calling vs. True AI Agents](09_function_calling_vs_true_ai_agents.md)
* Critical distinction: **Function Calling $\neq$ Agency**.
* Skilled Assistant (Single-step function caller) vs. Autonomous Project Manager (True Agent loop).
* The 7 Distinguishing Properties of autonomous agents.
* Code comparison: Single-step API call vs. LangChain Agent Executor pattern.
* The 9-Step Roadmap for upgrading function callers into full agents.

### [Module 10: Summary, Best Practices, & Agent Architecture Blueprint](10_summary_best_practices_and_agent_architecture_blueprint.md)
* Master Architecture Blueprint synthesizing PEAS, 4 Pillars, Memory, ReAct, and Guardrails.
* Master Comparative Matrix covering all 7 agent paradigms.
* Top production deployment rules and mitigation strategies for infinite loops, prompt injections, and API costs.

---

## 💻 Practical Python Projects (`AAM_2/project/`)

Complementing the theoretical submodules, 3 complete executable Python reference scripts are available in the project directory:

1. **[01_peas_agent_simulation.py](../project/01_peas_agent_simulation.py)**: Simulates and compares Simple Reflex (Streetlight flicker), Model-Based Reflex (Sun glare driving), and Utility-Based (Travel booking) agent logic in pure Python.
2. **[02_react_planning_and_tools.py](../project/02_react_planning_and_tools.py)**: Implements an in-memory ReAct (Thought-Action-Observation) control loop with custom mock tool wrappers and intermediate scratchpads.
3. **[03_agent_vs_function_calling.py](../project/03_agent_vs_function_calling.py)**: Demonstrates the exact structural difference between a single-step function caller and an autonomous Agent Executor.