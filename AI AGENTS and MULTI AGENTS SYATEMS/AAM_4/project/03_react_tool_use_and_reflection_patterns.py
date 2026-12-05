"""
03_react_tool_use_and_reflection_patterns.py
---------------------------------------------
Demonstration of ReAct (Thought-Action-Observation), Tool Use, and Reflection Design Patterns.
"""

import time

# --- DESIGN PATTERN 3: TOOL DEFINITIONS ---
class ToolRegistry:
    @staticmethod
    def web_search(query: str) -> str:
        if "quantum computing" in query.lower():
            return "Observation: Quantum computing uses qubits and superposition to solve complex problems exponentially faster."
        return f"Observation: Search results for '{query}': No recent news found."

    @staticmethod
    def calculator(expression: str) -> str:
        try:
            val = eval(expression)
            return f"Observation: Result of '{expression}' = {val}"
        except Exception as e:
            return f"Observation: Math Error: {e}"


# --- DESIGN PATTERN 2: REACT AGENT LOOP ---
class ReActAgent:
    def __init__(self):
        self.tools = ToolRegistry()

    def run(self, user_query: str):
        print(f"\n[ReAct Agent] Processing Query: '{user_query}'")
        
        # Step 1: Initial Thought & Tool Selection
        thought_1 = "Thought: The user is asking about quantum computing and math. I need to first look up quantum computing details."
        print(f"  {thought_1}")
        action_1 = "Action: web_search('quantum computing')"
        print(f"  {action_1}")
        obs_1 = self.tools.web_search("quantum computing")
        print(f"  {obs_1}")

        # Step 2: Next Thought based on Observation
        thought_2 = "Thought: Now I need to calculate 25 * 40 for the requested math part."
        print(f"  {thought_2}")
        action_2 = "Action: calculator('25 * 40')"
        print(f"  {action_2}")
        obs_2 = self.tools.calculator("25 * 40")
        print(f"  {obs_2}")

        # Final Synthesis
        thought_3 = "Thought: I have obtained all external observations needed for the final answer."
        print(f"  {thought_3}")
        final_answer = f"Final Answer: Quantum computing uses qubits for superposition. 25 * 40 = 1000."
        print(f"  => {final_answer}")
        return final_answer


# --- DESIGN PATTERN 4: REFLECTION PATTERN ---
class ReflectiveAgent:
    """
    Reflection Pattern:
    Initial Generation -> Critic Evaluation -> Refined Generation -> Integrated Memory
    """
    def __init__(self):
        pass

    def generate_and_reflect(self, prompt: str):
        print(f"\n[Reflective Agent] Task: '{prompt}'")
        
        # 1. Initial Generation
        draft = "Gravity is a fundamental curvature of 4D spacetime defined by general relativity."
        print(f"  [Initial Generation]: '{draft}'")

        # 2. Evaluation / Critique
        print("  [Critic Evaluation]: Reviewing draft against target audience constraint (5-year-old)...")
        critique = "Critique: Output contains overly technical jargon ('4D spacetime', 'general relativity') inappropriate for a 5-year-old child."
        print(f"  {critique}")

        # 3. Refinement
        refined = "Gravity is like an invisible magic blanket pulling everything down so we don't float into space!"
        print(f"  [Refined Generation]: '{refined}'")

        # 4. Integrated Memory
        print("  [Memory Integration]: Saved lesson: 'Use child-friendly analogies for explanations' to Episodic Memory.")
        return refined


if __name__ == "__main__":
    print("=" * 60)
    print("REACT, TOOL USE & REFLECTION DESIGN PATTERNS")
    print("=" * 60)

    # 1. ReAct & Tool Use Execution
    react_agent = ReActAgent()
    react_agent.run("Explain quantum computing and calculate 25 * 40")

    # 2. Reflection Execution
    reflect_agent = ReflectiveAgent()
    reflect_agent.generate_and_reflect("Explain gravity to a 5-year-old")
