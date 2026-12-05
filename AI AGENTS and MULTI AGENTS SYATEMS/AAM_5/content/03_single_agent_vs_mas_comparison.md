# 03. Single Agent vs. MAS Comparison

[← Previous Module: 02. Why We Need MAS](02_why_we_need_mas_scale_distribution_dynamics.md) | [Master Navigation Summary](summary.md) | [Next Module: 04. Core Building Blocks of MAS →](04_core_building_blocks_of_mas.md)

---

## 1. Decision Criteria: Do We Always Need MAS?

Not every problem warrants the communication overhead, message passing, and coordination complexity of a Multi-Agent System.

### When to Use a Single Agent
* **Small-scale scope**: Simple, self-contained tasks.
* **Centralized knowledge**: All required data fits easily in one memory buffer or database.
* **Stable environment**: Context is predictable and static.
* **Examples**:
  * City bus schedule lookup chatbot.
  * Single-room thermostat controller.
  * Basic factual Q&A language model.

### When to Use a Multi-Agent System (MAS)
* **Complex scope**: Task exceeds single context limits or requires domain specialization.
* **Distributed environment**: Information/sensors spread across locations or privacy boundaries.
* **Dynamic settings**: Fast-changing real-world inputs require parallel responsiveness.
* **Examples**:
  * Smart power grid load balancing.
  * Autonomous vehicle fleet & traffic light management.
  * Healthcare + Finance + Travel multi-domain LLM trip planner.

---

## 2. Single Agent vs. Multi-Agent System Comparison Matrix

| Aspect | Single Agent System | Multi-Agent System (MAS) |
| :--- | :--- | :--- |
| **Problem Size** | Small, bounded, manageable. | Large, open-ended, complex. |
| **Knowledge Distribution** | Centralized in one memory buffer. | Distributed across specialized agents. |
| **Environment** | Stable, predictable. | Dynamic, rapidly changing. |
| **Strengths** | Simple design, fast execution for lightweight tasks, minimal overhead. | Highly scalable, flexible, fault-tolerant, specialized expertise. |
| **Limitations** | Knowledge overload, performance bottleneck, single point of failure. | High design complexity, inter-agent communication overhead, potential coordination conflicts. |
| **Example Use Case** | One FAQ chatbot. | Network of specialized domain LLM agents (Legal, Medical, Finance). |

---

## 3. Rule of Thumb

> **Rule of Thumb**: If the task is simple, stable, and centralized, use a single agent. When the problem space becomes large, distributed, and dynamic, deploy a Multi-Agent System.

---

[← Previous Module: 02. Why We Need MAS](02_why_we_need_mas_scale_distribution_dynamics.md) | [Master Navigation Summary](summary.md) | [Next Module: 04. Core Building Blocks of MAS →](04_core_building_blocks_of_mas.md)
