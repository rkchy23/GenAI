"""
03_react_and_meta_prompting.py
------------------------------
Demonstrates:
1. ReAct (Reasoning + Acting) Prompt Structure.
2. Automated Meta-Prompting (Optimizing system prompts dynamically).
3. Prompt Evaluation & Failure Mode Analysis.
"""

class ReActPromptBuilder:
    @staticmethod
    def build_react_template(user_query: str) -> str:
        return (
            f"Answer using Thought, Action, and Observation steps:\n"
            f"Question: {user_query}\n"
            f"Thought 1: Identify missing info.\n"
            f"Action 1: Search[query]\n"
            f"Observation 1: Result from search tool.\n"
            f"Thought 2: Analyze observation and summarize.\n"
            f"Final Answer: Your final verified answer."
        )

class MetaPromptOptimizer:
    @staticmethod
    def optimize_prompt(base_prompt: str, feedback: str) -> str:
        return (
            f"You are a Master Prompt Engineer.\n"
            f"Original Prompt: '{base_prompt}'\n"
            f"Failure Feedback: '{feedback}'\n"
            f"Task: Rewrite prompt to eliminate ambiguities and add JSON constraints."
        )

def run_demo():
    print("=== Module 3: ReAct & Meta-Prompting Optimizer ===")
    
    print("--- ReAct Prompt Template ---")
    print(ReActPromptBuilder.build_react_template("What is the stock price of Apple?"))

    print("\n--- Meta-Prompt Optimization ---")
    base = "Write a summary of this document."
    fb = "Output was verbose and lacked bullet points."
    opt = MetaPromptOptimizer.optimize_prompt(base, fb)
    print(opt)

if __name__ == "__main__":
    run_demo()
