# 06. Introduction to CrewAI Framework

[← Previous Module: 05. Building Hybrid MAS](05_building_hybrid_mas_and_pattern_mapping.md) | [Master Navigation Summary](summary.md) | [Next Module: 07. Core Components of CrewAI →](07_core_components_of_crewai.md)

---

## 1. What is CrewAI?

**CrewAI** is an open-source Python multi-agent orchestration framework created by **João Moura**. It automates agent role assignment, task execution order, shared memory, and tool integration.

> **Virtual Workplace Analogy**:
> * **Crew**: The organization / project manager.
> * **Agent**: Team member with a specific role, backstory, and skill set.
> * **Task**: Specific job ticket with expected outputs.
> * **Process**: Workflow execution model (Sequential or Hierarchical).

---

## 2. Framework Comparison: LangChain vs. CrewAI

| Feature | LangChain | CrewAI |
| :--- | :--- | :--- |
| **Orchestration Model** | Manual wiring of chains, memory, and outputs in Python code. | Automated via declarative `Crew` objects. |
| **Role-Based Agents** | Roles manually prompt-engineered per LLM chain. | Explicit roles (`role`, `goal`, `backstory`) enforced natively by framework. |
| **Memory Management** | Manual memory chaining buffers per agent. | Built-in short-term, long-term, and shared memory out-of-the-box. |
| **Tool & API Integration** | Manual per-agent tool wrapping and parameter parsing. | Tools attach directly as customizable plugins (`tools=[...]`). |
| **Prototyping & Scaling** | Ideal for single agents or custom chains; complex for large MAS. | Purpose-built for rapid multi-agent prototyping and large crews. |

---

## 3. Summary & Transition

CrewAI abstracts low-level message passing so developers can focus on agent roles and task objectives.

In **Module 07**, we break down the **Core Components of CrewAI**.

---

[← Previous Module: 05. Building Hybrid MAS](05_building_hybrid_mas_and_pattern_mapping.md) | [Master Navigation Summary](summary.md) | [Next Module: 07. Core Components of CrewAI →](07_core_components_of_crewai.md)
