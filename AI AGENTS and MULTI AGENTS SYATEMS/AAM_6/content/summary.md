# Module 6: Building Multi-Agent Systems (LangChain & CrewAI)

Welcome to **Module 6: Building Multi-Agent Systems**. This hands-on module covers constructing multi-agent architectures in LangChain (Centralized, Decentralized, Hybrid) and advanced orchestration using **CrewAI**.

> **Original Complete Course Document**: [building_mas_original.md](building_mas_original.md)

---

## 📚 Table of Contents & Submodules

1. [01. Why LangChain for Multi-Agent Systems](01_why_langchain_for_multi_agent_systems.md)
   * Practical Objectives & The Practical MAS Stack
   * Four Pillars of LangChain: Native LLM Integration, Easy Tools, Built-in Memory, Modular Design

2. [02. Building a ReAct Agent with LangChain](02_building_react_agent_with_langchain.md)
   * Step-by-step Code Walkthrough
   * Environment, LLM, Tavily Search Tool, Memory System Setup
   * Internal ReAct Execution Loop

3. [03. Building Centralized MAS with LangChain](03_building_centralized_mas_with_langchain.md)
   * Scenario: Centralized Customer Support System
   * Manager / Worker Pattern Realization (Orchestrator + Product/Policy/General Agents)
   * Workflow Steps

4. [04. Building Decentralized MAS with LangChain](04_building_decentralized_mas_with_langchain.md)
   * Scenario: Decentralized Peer Support System
   * Peer / Swarm Pattern Realization (Peer Forwarding Loop)
   * Benefits & Trade-offs

5. [05. Building Hybrid MAS & Pattern Mapping](05_building_hybrid_mas_and_pattern_mapping.md)
   * Hybrid MAS Architecture in LangChain
   * Relating Design Patterns to Architectures Matrix
   * Limitations of Manual LangChain MAS Orchestration

6. [06. Introduction to CrewAI Framework](06_introduction_to_crewai_framework.md)
   * What is CrewAI? Virtual Workplace Analogy
   * LangChain vs. CrewAI Framework Comparison Matrix

7. [07. Core Components of CrewAI](07_core_components_of_crewai.md)
   * Foundational Elements: Crew, Agents (role, goal, backstory), Tasks (description, output, context), Processes
   * Sequential vs. Hierarchical Execution

8. [08. Hierarchical Process: Manager LLM vs. Manager Agent](08_hierarchical_process_manager_llm_vs_manager_agent.md)
   * Hierarchical Task Delegation Mechanics
   * Manager LLM (`manager_llm="gemini/gemini-2.5-flash"`) vs. Custom Manager Agent (`manager_agent=Agent(...)`)
   * Detailed Comparison Table

9. [09. Hands-on Building First CrewAI System](09_hands_on_building_first_crewai_system.md)
   * Step-by-Step CrewAI Script Implementation
   * Research Specialist Agent & Creative Writer Agent
   * Complete Execution Lifecycle

10. [10. Summary, Best Practices & Framework Synthesis](10_summary_best_practices_and_framework_synthesis.md)
    * Five Core Takeaways
    * Framework Comparison Summary Matrix
    * Links to Python Reference Code

---

## 🛠️ Executable Python Reference Projects

The hands-on Python scripts located in the `../project/` directory demonstrate these concepts in code:

* [`01_langchain_react_and_centralized_mas.py`](../project/01_langchain_react_and_centralized_mas.py): ReAct single agent and Centralized Manager/Worker MAS in Python.
* [`02_langchain_decentralized_and_hybrid_mas.py`](../project/02_langchain_decentralized_and_hybrid_mas.py): Decentralized peer forwarding and Hybrid coordinator-specialist MAS.
* [`03_crewai_multi_agent_workflow.py`](../project/03_crewai_multi_agent_workflow.py): Complete executable CrewAI workflow (Research Specialist + Creative Writer sequential crew kickoff).