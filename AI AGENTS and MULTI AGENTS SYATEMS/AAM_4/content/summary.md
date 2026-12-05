# Module 4: Agent Architectures & Design Patterns

Welcome to **Module 4: Agent Architectures & Design Patterns**. This comprehensive course covers foundational cognitive frameworks, classical and modern agent designs, hybrid control systems, and enterprise design patterns for LLM-based autonomous agents.

> **Original Complete Course Document**: [architecture_and_patterns_original.md](architecture_and_patterns_original.md)

---

## 📚 Table of Contents & Submodules

1. [01. Why Agent Architectures Matter](01_why_agent_architectures_matter.md)
   * The Four Pillars of Architecture: Scalability, Efficiency, Adaptability, Control
   * Difference Between Architecture & Design Patterns
   * Software Architecture vs. Agent Architecture

2. [02. Deliberative Architecture & World Models](02_deliberative_architecture_and_world_models.md)
   * Sense-Plan-Act Loop & Symbolic Logic
   * Chess Grandmaster Analogy & Preconditions/Effects
   * LLM as the Deliberative Planner & The Frame Problem
   * Strengths & Weaknesses (Analysis Paralysis vs. Latency)

3. [03. Reactive Architecture & Subsumption Networks](03_reactive_architecture_and_subsumption_networks.md)
   * Sense-Act Paradigm & Cockroach Reflex Analogy
   * Subsumption Architecture & Layer Suppression
   * Comparative Matrix: Deliberative vs. Reactive

4. [04. Belief–Desire–Intention (BDI) Architecture](04_bdi_architecture_beliefs_desires_intentions.md)
   * Mental States: Beliefs, Desires, Intentions
   * Blending Reactivity & Deliberation (Plan Libraries)
   * LLMs in BDI Frameworks & Comparison Table

5. [05. Layered (Hybrid) Architectures](05_layered_hybrid_architectures.md)
   * Three Key Control Layers: Reactive, Behavioral, Deliberative
   * Autonomous Vehicle Case Study
   * LLM Modes of Operation & Control Flow

6. [06. CoALA: Cognitive Architectures for Language Agents](06_coala_cognitive_architecture_for_language_agents.md)
   * Core Pillars: Memory Modules (Working, Episodic, Semantic, Procedural)
   * Action Space: External Grounding vs. Internal Actions
   * Propose-Evaluate-Select Decision Loop & Evolutionary Ladder
   * Master Architecture Matrix

7. [07. Design Pattern 1: Planning & Search](07_design_pattern_1_planning_and_search.md)
   * Architecture vs. Design Patterns (City Plan vs. Floor Plan)
   * Core Components: World Model, Goals, Actions, Planner
   * State-Space vs. Plan-Space Search & Replanning

8. [08. Design Pattern 2: ReAct & Agent Comparison](08_design_pattern_2_react_and_agent_comparison.md)
   * Thought-Action-Observation Loop
   * Combating Hallucinations & Multi-Step Reasoning
   * Planning Pattern vs. ReAct Pattern Comparison
   * ReAct Agent vs. Reactive Agent Comparison

9. [09. Design Patterns 3 & 4: Tool Use & Reflection](09_design_patterns_3_and_4_tool_use_and_reflection.md)
   * Pattern 3: Tool Use in Planning vs. ReAct
   * Pattern 4: Reflection & Meta-Cognitive Self-Correction
   * The Four-Step Learning Cycle & Real-World Examples

10. [10. Summary, Best Practices & Master Architecture Matrix](10_summary_best_practices_and_master_architecture_matrix.md)
    * Master Design Patterns Comparison Table
    * Key Synthesis & Strategic Takeaways

---

## 🛠️ Executable Python Reference Projects

The hands-on Python scripts located in the `../project/` directory demonstrate these concepts in code:

* [`01_deliberative_vs_reactive_simulation.py`](../project/01_deliberative_vs_reactive_simulation.py): Comparative simulation of Deliberative Sense-Plan-Act vs. Reactive Sense-Act.
* [`02_bdi_and_layered_hybrid_agent.py`](../project/02_bdi_and_layered_hybrid_agent.py): Implementation of Belief-Desire-Intention state tracking and Layered Hybrid execution.
* [`03_react_tool_use_and_reflection_patterns.py`](../project/03_react_tool_use_and_reflection_patterns.py): Demonstration of ReAct reasoning, Tool Use execution, and Reflection self-correction loops.