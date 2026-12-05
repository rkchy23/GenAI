# 07. Core Components of CrewAI

[← Previous Module: 06. Intro to CrewAI Framework](06_introduction_to_crewai_framework.md) | [Master Navigation Summary](summary.md) | [Next Module: 08. Hierarchical Process & Manager LLM →](08_hierarchical_process_manager_llm_vs_manager_agent.md)

---

## 1. The Four Foundational Components

```
┌────────────────────────────────────────────────────────────────────────┐
│                        CREWAI FOUNDATION                               │
├────────────────────────────────────────────────────────────────────────┤
│ 1. CREW    : Orchestrator wiring agents, tasks, and processes         │
│ 2. AGENTS  : Autonomous workers with role, goal, backstory, and LLM   │
│ 3. TASKS   : Unit of work specifying description, output, and context │
│ 4. PROCESS : Execution workflow model (Sequential or Hierarchical)    │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Component 1: Crew (The System)

The `Crew` object is the container that ties agents and tasks into an executable unit:

```python
from crewai import Crew

crew = Crew(
    agents=[research_agent, writer_agent],
    tasks=[task1, task2],
    verbose=True
)
```

---

## 3. Component 2: Agents (Roles + Behavior)

Each agent is defined with a distinct persona and capability set:

```python
from crewai import Agent

research_agent = Agent(
    role="Research Specialist",
    goal="Research interesting facts about {topic}",
    backstory="You are an expert fact-checker adept at finding domain insights.",
    verbose=True,
    llm=llm
)
```

---

## 4. Component 3: Tasks (Work Units)

Tasks define clear goals, expected output formats, assigned agents, and upstream context dependencies:

```python
from crewai import Task

task1 = Task(
    description="Find 3-5 interesting facts about {topic}.",
    expected_output="A bullet list of 3-5 facts",
    agent=research_agent
)

task2 = Task(
    description="Write a 100-word blog summary based on research facts.",
    expected_output="A cohesive 100-word blog post summary",
    agent=writer_agent,
    context=[task1]  # Depends on Task 1 output
)
```

---

## 5. Component 4: Processes (Execution Models)

1. **Sequential Execution (`Process.sequential`)**: Tasks execute in linear sequence (`Task 1 -> Task 2 -> Task 3`). Output of Task 1 automatically feeds into Task 2 context.
2. **Hierarchical Execution (`Process.hierarchical`)**: Manager agent or Manager LLM delegates tasks dynamically to worker agents based on workload.

---

## 6. Summary & Transition

Understanding these core components enables structured multi-agent system design.

In **Module 08**, we explore the **Hierarchical Process** with Manager LLMs and Manager Agents.

---

[← Previous Module: 06. Intro to CrewAI Framework](06_introduction_to_crewai_framework.md) | [Master Navigation Summary](summary.md) | [Next Module: 08. Hierarchical Process & Manager LLM →](08_hierarchical_process_manager_llm_vs_manager_agent.md)
