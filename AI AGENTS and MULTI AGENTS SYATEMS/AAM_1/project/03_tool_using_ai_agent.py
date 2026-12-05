"""
03_tool_using_ai_agent.py
-------------------------
Demonstrates:
1. ReAct Autonomous AI Agent Execution Loop.
2. Dynamic Tool Calling & Action Execution.
3. Conversational Memory Management.
"""

from typing import Dict, Any, List

class ToolRegistry:
    @staticmethod
    def get_weather(location: str) -> str:
        return f"Weather for {location}: 24°C, Partly Cloudy."

    @staticmethod
    def search_flights(destination: str) -> str:
        return f"Flights to {destination}: Flight AI101 ($750, Direct), Flight AI202 ($820, 1 Stop)."

    @staticmethod
    def book_hotel(city: str) -> str:
        return f"Hotel reserved in {city}: Grand Central Hotel ($150/night)."

class AutonomousTravelAgent:
    def __init__(self):
        self.memory: List[Dict[str, str]] = []
        self.tools = {
            "get_weather": ToolRegistry.get_weather,
            "search_flights": ToolRegistry.search_flights,
            "book_hotel": ToolRegistry.book_hotel,
        }

    def plan_and_execute(self, user_goal: str) -> str:
        print(f"=== Autonomous AI Agent Goal: '{user_goal}' ===")
        self.memory.append({"role": "user", "content": user_goal})
        
        # Step 1: Simulated LLM Thought 1
        print("\n[Thought 1] Goal requires checking weather, flights, and hotel for Tokyo.")
        print("[Action 1] Invoking Tool: get_weather('Tokyo')")
        obs1 = self.tools["get_weather"]("Tokyo")
        print(f"[Observation 1] {obs1}")
        
        # Step 2: Simulated LLM Thought 2
        print("\n[Thought 2] Weather is clear. Now searching flight availability to Tokyo.")
        print("[Action 2] Invoking Tool: search_flights('Tokyo')")
        obs2 = self.tools["search_flights"]("Tokyo")
        print(f"[Observation 2] {obs2}")
        
        # Step 3: Simulated LLM Thought 3
        print("\n[Thought 3] Flight AI101 is available. Now reserving hotel near airport.")
        print("[Action 3] Invoking Tool: book_hotel('Tokyo')")
        obs3 = self.tools["book_hotel"]("Tokyo")
        print(f"[Observation 3] {obs3}")
        
        # Step 4: Final Synthesis
        final_answer = (
            f"Trip Plan Accomplished!\n"
            f"- Weather: {obs1}\n"
            f"- Flight: {obs2}\n"
            f"- Hotel: {obs3}"
        )
        
        self.memory.append({"role": "assistant", "content": final_answer})
        return final_answer

if __name__ == "__main__":
    agent = AutonomousTravelAgent()
    res = agent.plan_and_execute("Plan a trip to Tokyo for next week")
    print("\n=== Agent Deliverable Output ===")
    print(res)
