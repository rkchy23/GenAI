"""
02_react_planning_and_tools.py

Demonstrates an in-memory ReAct (Reason + Act + Observe) agent control loop.
Features:
- Sub-goal decomposition scratchpad
- Custom tool registry (web_search, calculator, book_hotel)
- Iterative loop handling observations and self-correction
"""

import json
from typing import Dict, Any, Callable


# =====================================================================
# 1. Tool Registry & Declarations
# =====================================================================

def web_search(query: str) -> str:
    """Mock web search tool."""
    query_lower = query.lower()
    if "italian restaurant" in query_lower:
        return json.dumps([
            {"name": "Trattoria Roma", "rating": 4.7, "price": "$$"},
            {"name": "Osteria Bella", "rating": 4.9, "price": "$$$"},
        ])
    elif "weather" in query_lower:
        return "25°C Sunny"
    else:
        return f"Results for '{query}': No specific matches found."


def calculator(expression: str) -> str:
    """Mock calculator tool."""
    try:
        # Safe mathematical evaluation subset
        allowed = set("0123456789+-*/(). ")
        if not all(c in allowed for c in expression):
            return "Error: Invalid expression"
        val = eval(expression, {"__builtins__": None}, {})
        return str(val)
    except Exception as e:
        return f"Error calculating: {e}"


def book_hotel(hotel_name: str, date: str) -> str:
    """Mock booking tool."""
    return f"SUCCESS: Reservation confirmed at '{hotel_name}' for date {date}. Booking ID: HTL-8821"


TOOLS: Dict[str, Callable] = {
    "web_search": web_search,
    "calculator": calculator,
    "book_hotel": book_hotel,
}


# =====================================================================
# 2. ReAct Agent Engine
# =====================================================================

class ReActAgent:
    """
    Implements a ReAct control loop simulating LLM Thought-Action-Observation turns.
    """
    def __init__(self, max_iterations: int = 5):
        self.max_iterations = max_iterations
        self.scratchpad = []

    def log(self, step_type: str, content: str):
        entry = f"{step_type.upper()}: {content}"
        self.scratchpad.append(entry)
        print(f"  {entry}")

    def run(self, goal: str):
        print(f"GOAL RECEIVED: '{goal}'\n" + "-" * 50)
        
        # Step 1: Initial Thought & Planning
        self.log("Thought 1", "I need to search for top Italian restaurants nearby first.")
        
        # Action 1: Search restaurants
        self.log("Action 1", "call tool web_search(query='Italian restaurant')")
        obs1 = TOOLS["web_search"]("Italian restaurant")
        self.log("Observation 1", obs1)

        # Step 2: Reason over observation & select tool 2
        self.log("Thought 2", "Osteria Bella has the highest rating (4.9). I will reserve a table/hotel slot there.")
        
        # Action 2: Book reservation
        self.log("Action 2", "call tool book_hotel(hotel_name='Osteria Bella', date='2025-10-01')")
        obs2 = TOOLS["book_hotel"]("Osteria Bella", "2025-10-01")
        self.log("Observation 2", obs2)

        # Step 3: Final Synthesis & Termination
        self.log("Thought 3", "Booking confirmation received. Goal is complete.")
        final_answer = "I have booked a table at Osteria Bella (Rating 4.9) for 2025-10-01. Confirmation ID: HTL-8821."
        self.log("Final Answer", final_answer)
        
        print("-" * 50)
        print("AGENT EXECUTION COMPLETE.\n")
        return final_answer


if __name__ == "__main__":
    agent = ReActAgent()
    result = agent.run("Find me the best Italian restaurant and book a table for Oct 1st.")
