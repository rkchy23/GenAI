"""
01_langchain_react_and_centralized_mas.py
-----------------------------------------
Implementation of ReAct Agent mechanics and Centralized Manager/Worker MAS.
"""

# --- 1. REACT AGENT SIMULATION ---
class ReActAgent:
    def __init__(self, name):
        self.name = name

    def run(self, query):
        print(f"\n[{self.name} ReAct Loop] Processing: '{query}'")
        print("  [Thought]: Need to verify user query against domain knowledge.")
        print("  [Action]: Executing domain search tool...")
        obs = f"Found data relevant to '{query}'"
        print(f"  [Observation]: {obs}")
        print("  [Thought]: Re-evaluating output with context buffer...")
        ans = f"Synthesized ReAct answer for '{query}'"
        print(f"  => {ans}")
        return ans


# --- 2. CENTRALIZED MANAGER/WORKER MAS ---
class CentralizedOrchestrator:
    def __init__(self):
        self.workers = {
            "product": ProductAgent(),
            "policy": PolicyAgent(),
            "general": GeneralAgent()
        }

    def route_query(self, user_query):
        print(f"\n[Centralized Orchestrator] Intercepted user query: '{user_query}'")
        q_lower = user_query.lower()
        
        # Intent classification & routing logic
        if "warranty" in q_lower or "policy" in q_lower or "return" in q_lower:
            selected_domain = "policy"
        elif "laptop" in q_lower or "spec" in q_lower or "product" in q_lower:
            selected_domain = "product"
        else:
            selected_domain = "general"

        print(f"  [Routing]: Intent classified -> Target Worker = '{selected_domain.capitalize()} Agent'")
        worker = self.workers[selected_domain]
        response = worker.execute(user_query)
        print(f"  [Centralized Output]: Delivery to user -> '{response}'")
        return response


class ProductAgent:
    def execute(self, query):
        return f"[Product Worker]: Product specs retrieved for query: '{query}'"

class PolicyAgent:
    def execute(self, query):
        return f"[Policy Worker]: Policy & warranty guidelines retrieved for query: '{query}'"

class GeneralAgent:
    def execute(self, query):
        return f"[General Worker]: General assistance provided for query: '{query}'"


if __name__ == "__main__":
    print("=" * 60)
    print("LANGCHAIN REACT & CENTRALIZED MAS DEMONSTRATION")
    print("=" * 60)

    # 1. ReAct Single Agent Run
    react_bot = ReActAgent("Support_ReAct_Bot")
    react_bot.run("What are the features of Gemini 2.5 Flash?")

    # 2. Centralized Manager/Worker Run
    orchestrator = CentralizedOrchestrator()
    orchestrator.route_query("What is the warranty policy for laptops?")
    orchestrator.route_query("Show me laptop product specifications")
