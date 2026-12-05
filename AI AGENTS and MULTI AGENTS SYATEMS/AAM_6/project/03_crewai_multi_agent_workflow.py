"""
03_crewai_multi_agent_workflow.py
---------------------------------
Executable CrewAI Multi-Agent Workflow (Research Specialist + Creative Writer).
Includes an explicit CrewAI abstraction fallback for pure Python verification.
"""

import sys

def run_crewai_workflow():
    try:
        from crewai import LLM, Agent, Task, Crew
        print("[CrewAI Framework] Initializing CrewAI Agents and Tasks...")

        llm = LLM(
            model="gemini/gemini-2.5-flash",
            temperature=0.1
        )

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

        task1 = Task(
            description="Find 3-5 interesting and recent facts about {topic}.",
            expected_output="A bullet list of 3-5 facts",
            agent=research_agent
        )

        task2 = Task(
            description="Write a 100-word blog post summary about {topic} using facts from research.",
            expected_output="A cohesive 100-word blog post summary",
            agent=writer_agent,
            context=[task1]
        )

        crew = Crew(
            agents=[research_agent, writer_agent],
            tasks=[task1, task2],
            verbose=True
        )

        res = crew.kickoff(inputs={"topic": "The future of electric vehicles"})
        print("\n[CrewAI Workflow Result]:")
        print(res)

    except ImportError:
        print("[Notice]: CrewAI library not found in local environment. Running structural Simulation Mode...")
        run_simulated_crew()
    except Exception as e:
        print(f"[Execution Note]: CrewAI API call skipped ({e}). Running structural Simulation Mode...")
        run_simulated_crew()


def run_simulated_crew():
    print("\n--- SIMULATED CREWAI WORKFLOW LIFECYCLE ---")
    topic = "The future of electric vehicles"
    print(f"Inputs: {{'topic': '{topic}'}}")

    # Step 1: Research Agent Task
    print("\n[Agent: Research Specialist]: Executing Task 1 (Research facts)...")
    facts = [
        "1. EV battery energy density has increased by 30% over the last 3 years.",
        "2. Solid-state batteries are entering commercial pilot production in 2026.",
        "3. Ultra-fast charging infrastructure now enables 80% charge in under 10 minutes."
    ]
    task1_output = "\n".join(facts)
    print(f"  [Task 1 Output]:\n{task1_output}")

    # Step 2: Writer Agent Task with Task 1 Context Dependency
    print("\n[Agent: Creative Writer]: Executing Task 2 with context=[task1]...")
    task2_output = (
        f"Blog Post Summary: The future of electric vehicles is accelerating rapidly. "
        f"With battery energy density rising by 30% and solid-state tech entering pilot production in 2026, "
        f"range anxiety is becoming a relic of the past. Enhanced ultra-fast charging systems now deliver an "
        f"80% charge in less than 10 minutes, making sustainable transportation practical worldwide."
    )
    print(f"  [Task 2 Output]:\n{task2_output}")
    print("\n[Crew Execution Complete]: Workflow finished successfully.")


if __name__ == "__main__":
    print("=" * 60)
    print("CREWAI MULTI-AGENT WORKFLOW DEMONSTRATION")
    print("=" * 60)
    run_crewai_workflow()
