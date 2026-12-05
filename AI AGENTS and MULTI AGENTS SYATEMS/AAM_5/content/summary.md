# Module 5: Introduction to Multi-Agent Systems (MAS)

Welcome to **Module 5: Introduction to Multi-Agent Systems (MAS)**. This comprehensive course explores why multi-agent architectures are essential, how agents perceive, act, reason, and learn, the differences between Centralized, Decentralized, and Hybrid MAS architectures, and enterprise MAS design patterns.

> **Original Complete Course Document**: [mas_intro_original.md](mas_intro_original.md)

---

## 📚 Table of Contents & Submodules

1. [01. Introduction to Multi-Agent Systems (MAS)](01_introduction_to_multi_agent_systems.md)
   * Physical World vs. LLM Multi-Agent Scenarios
   * Core Components of a Single Agent & Single-Agent Limitations
   * Failure Fragility & Performance Bottlenecks

2. [02. Why We Need MAS: Scale, Distribution & Dynamics](02_why_we_need_mas_scale_distribution_dynamics.md)
   * Music Festival Delegation Analogy
   * Driver 1: Complexity & Scale (Global Supply Chains)
   * Driver 2: Distribution (Smart Power Grids)
   * Driver 3: Dynamics (City Traffic Management)

3. [03. Single Agent vs. MAS Comparison](03_single_agent_vs_mas_comparison.md)
   * Decision Criteria & Rule of Thumb
   * Comparative Matrix: Single Agent vs. MAS

4. [04. Core Building Blocks of MAS](04_core_building_blocks_of_mas.md)
   * The 6 Building Blocks: Agents, Environment, Perception, Actions, Reasoning, Learning
   * Hospital Specialists & Airport Cleaning Robot Analogies

5. [05. Perception, Action, Reasoning & Learning](05_mas_perception_action_reasoning_and_learning.md)
   * Input-Output Loop: Physical Robots vs. LLM Agents
   * Reasoning in MAS: Local Goals vs. Global System Objectives
   * Four Learning Paradigms in MAS (Reinforcement, Supervised, Unsupervised, Collaborative)

6. [06. MAS Architectures Overview & Centralized Model](06_mas_architectures_overview_and_centralized_model.md)
   * MAS Architecture vs. Design Patterns
   * Centralized Architecture Model (Orchestra Conductor Analogy)
   * Workflow, Strengths & Limitations of Centralized Systems

7. [07. Decentralized MAS Architecture](07_decentralized_mas_architecture.md)
   * Concept & Open-Source Community Analogy
   * Six-Step Workflow of Decentralized LLM Chatbots
   * Limitations: Communication Overhead, Knowledge Inconsistency, Coordination Complexity

8. [08. Hybrid MAS Architecture](08_hybrid_mas_architecture.md)
   * Concept & Enterprise Engineering VP Analogy
   * Three Execution Stages (Strategy, Execution, Synthesis)
   * Cross-Border E-Commerce Case Study
   * Master Architectural Comparison Matrix (Centralized vs. Decentralized vs. Hybrid)

9. [09. MAS Design Patterns Part 1: Manager/Worker & Peer/Swarm](09_mas_design_patterns_part_1_manager_worker_and_peer_swarm.md)
   * Pattern 1: Manager / Worker (Structure, Advantages, Limitations)
   * Pattern 2: Peer / Swarm (Emergent Behavior, Literature Review Case Study, Advantages, Limitations)

10. [10. MAS Design Patterns Part 2: Federated Teams & Sequential Pipeline](10_mas_design_patterns_part_2_federated_teams_and_sequential_pipeline.md)
    * Pattern 3: Federated Teams / Specialist Agents (Consulting Firm Analogy)
    * Pattern 4: Sequential / Pipeline Orchestration (CI/CD Pipeline Analogy)
    * Master Design Patterns Comparison Matrix & Synthesis

---

## 🛠️ Executable Python Reference Projects

The hands-on Python scripts located in the `../project/` directory demonstrate these concepts in code:

* [`01_single_vs_mas_simulation.py`](../project/01_single_vs_mas_simulation.py): Comparative simulation of Single Agent task overload vs. Multi-Agent specialized task division.
* [`02_mas_architectures_centralized_decentralized_hybrid.py`](../project/02_mas_architectures_centralized_decentralized_hybrid.py): Demonstration of Centralized, Decentralized, and Hybrid MAS workflows.
* [`03_mas_design_patterns_demo.py`](../project/03_mas_design_patterns_demo.py): Implementation of Manager/Worker, Peer/Swarm, Federated Teams, and Sequential Pipeline patterns.