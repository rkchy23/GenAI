# 09. Hands-on Building First CrewAI System

[← Previous Module: 08. Hierarchical Process](08_hierarchical_process_manager_llm_vs_manager_agent.md) | [Master Navigation Summary](summary.md) | [Next Module: 10. Summary & Framework Synthesis →](10_summary_best_practices_and_framework_synthesis.md)

---

## 1. Step-by-Step CrewAI Script Implementation

We build an automated multi-agent content generation crew:

```python
import os
from dotenv import load_dotenv
from crewai import LLM, Agent, Task, Crew

# 1. Environment Setup
load_dotenv()

# 2. LLM Initialization (Gemini 2.5 Flash)
llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.1
)

# 3. Agent Creation
research_agent = Agent(
    role="Research Specialist",
    goal="Research interesting and recent facts about the topic: {topic}",
    backstory="You are an expert fact-checker skilled at finding domain insights.",
    verbose=True,
    llm=llm
)

writer_agent = Agent(
    role="Creative Writer",
    goal="Write a short blog summary using the research facts",
    backstory="You are skilled at writing engaging summaries based on research content.",
    verbose=True,
    llm=llm
)

# 4. Task Definitions
task1 = Task(
    description="Find 3-5 interesting and recent facts about {topic}.",
    expected_output="A bullet list of 3-5 facts",
    agent=research_agent
)

task2 = Task(
    description="Write a 100-word blog post summary about {topic} using facts from research.",
    expected_output="A cohesive 100-word blog post summary",
    agent=writer_agent,
    context=[task1]  # Enforces dependency on Task 1 output
)

# 5. Crew Assembly
crew = Crew(
    agents=[research_agent, writer_agent],
    tasks=[task1, task2],
    verbose=True
)

# 6. Execution Kickoff
result = crew.kickoff(inputs={"topic": "The future of electric vehicles"})
print(result)
```

---

## 2. Complete Execution Lifecycle

1. **Kickoff**: Input `{topic: "The future of electric vehicles"}` is passed.
2. **Task 1 Execution**: `Research Specialist` searches for 3-5 facts.
3. **Context Handoff**: Results of Task 1 are injected into Task 2 context.
4. **Task 2 Execution**: `Creative Writer` crafts 100-word summary.
5. **Final Output**: The Crew delivers structured report.

---

## 3. Summary & Transition

CrewAI seamlessly manages agent context handoffs without manual code loops.

In **Module 10**, we conclude with **Master Summary & Framework Synthesis**.

---

[← Previous Module: 08. Hierarchical Process](08_hierarchical_process_manager_llm_vs_manager_agent.md) | [Master Navigation Summary](summary.md) | [Next Module: 10. Summary & Framework Synthesis →](10_summary_best_practices_and_framework_synthesis.md)
