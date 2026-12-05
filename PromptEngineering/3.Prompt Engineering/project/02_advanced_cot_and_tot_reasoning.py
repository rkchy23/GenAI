"""
02_advanced_cot_and_tot_reasoning.py
------------------------------------
Demonstrates:
1. Chain-of-Thought (CoT) Prompting ("Think step-by-step").
2. Self-Consistency Voting across multiple reasoning paths.
3. Tree-of-Thoughts (ToT) Search Tree Exploration.
"""

from typing import List, Dict

class ChainOfThoughtSimulator:
    @staticmethod
    def generate_cot_prompt(problem: str) -> str:
        return (
            f"Problem: {problem}\n"
            f"Let us break this down step by step:\n"
            f"1. Identify given values.\n"
            f"2. Formulate equation.\n"
            f"3. Compute intermediate steps.\n"
            f"4. State final answer."
        )

class TreeOfThoughtsSimulator:
    @staticmethod
    def explore_branches(problem: str) -> Dict[str, List[str]]:
        print(f"=== Tree of Thoughts (ToT) Branching for: '{problem}' ===")
        branches = {
            "Branch 1 (Aggressive)": ["Idea 1A: Direct market entry", "Idea 1B: Rapid scaling"],
            "Branch 2 (Conservative)": ["Idea 2A: Pilot testing", "Idea 2B: Local partnership"],
            "Branch 3 (Hybrid)": ["Idea 3A: Phased rollout", "Idea 3B: Risk-shared venture"]
        }
        for b_name, thoughts in branches.items():
            print(f"  [{b_name}]")
            for t in thoughts:
                print(f"    -> Evaluating node: {t}")
        return branches

def run_demo():
    print("=== Module 3: Advanced CoT & Tree of Thoughts (ToT) ===")
    problem = "A store has 15 apples. It sells 4, buys 10 more, and drops 2. How many remain?"
    
    print("--- Chain-of-Thought Prompt ---")
    print(ChainOfThoughtSimulator.generate_cot_prompt(problem))

    print("\n--- Tree of Thoughts Search ---")
    TreeOfThoughtsSimulator.explore_branches("Expand business into European market")

if __name__ == "__main__":
    run_demo()
