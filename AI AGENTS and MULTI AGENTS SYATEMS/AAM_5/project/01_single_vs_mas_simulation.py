"""
01_single_vs_mas_simulation.py
------------------------------
Simulation comparing Single Agent vs. Multi-Agent System (MAS) task processing.
"""

import time
import concurrent.futures

class SingleAgent:
    """
    Single Monolithic Agent:
    Handles Medical, Financial, and Legal queries sequentially.
    Suffers latency accumulation and knowledge context switching overhead.
    """
    def __init__(self):
        self.domains = ["Medical", "Financial", "Legal"]

    def process_all(self, tasks):
        print("\n[Single Agent] Processing multi-domain tasks sequentially...")
        start = time.perf_counter()
        results = []
        for task in tasks:
            # Simulate context switching overhead
            time.sleep(0.05)
            output = f"Processed '{task['query']}' using General Monolithic LLM."
            results.append(output)
            print(f"  -> Single Agent completed: {task['domain']} task")
        elapsed = (time.perf_counter() - start) * 1000
        print(f"[Single Agent] Total time taken: {elapsed:.2f} ms")
        return results


class SpecializedAgent:
    def __init__(self, domain):
        self.domain = domain

    def process(self, query):
        # Specialized fast domain processing
        time.sleep(0.02)
        return f"[{self.domain} Specialist] Successfully resolved: '{query}'"


class MultiAgentSystem:
    """
    Multi-Agent System (MAS):
    Dispatches tasks concurrently to specialized domain agents.
    """
    def __init__(self):
        self.agents = {
            "Medical": SpecializedAgent("Medical"),
            "Financial": SpecializedAgent("Financial"),
            "Legal": SpecializedAgent("Legal")
        }

    def process_all_parallel(self, tasks):
        print("\n[Multi-Agent System] Routing tasks to specialized domain agents concurrently...")
        start = time.perf_counter()
        results = []

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future_to_task = {
                executor.submit(self.agents[task['domain']].process, task['query']): task
                for task in tasks
            }
            for future in concurrent.futures.as_completed(future_to_task):
                res = future.result()
                results.append(res)
                print(f"  -> {res}")

        elapsed = (time.perf_counter() - start) * 1000
        print(f"[Multi-Agent System] Total time taken: {elapsed:.2f} ms")
        return results


if __name__ == "__main__":
    tasks = [
        {"domain": "Medical", "query": "Analyze patient diagnostic symptoms"},
        {"domain": "Financial", "query": "Calculate quarterly portfolio risk"},
        {"domain": "Legal", "query": "Review cross-border privacy policy"}
    ]

    print("=" * 60)
    print("SIMULATION: SINGLE AGENT VS MULTI-AGENT SYSTEM")
    print("=" * 60)

    # 1. Single Agent Run
    single_agent = SingleAgent()
    single_agent.process_all(tasks)

    # 2. Multi-Agent Run
    mas = MultiAgentSystem()
    mas.process_all_parallel(tasks)
