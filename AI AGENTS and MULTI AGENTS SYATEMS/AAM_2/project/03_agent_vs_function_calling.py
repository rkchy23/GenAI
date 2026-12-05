"""
03_agent_vs_function_calling.py

Demonstrates the structural distinction between:
Pattern 1: Single-Step Function Calling (Stateless API Invocation)
Pattern 2: True Autonomous Agent Executor (Multi-step ReAct loop with memory)
"""

import json
from typing import Dict, Any, List


# =====================================================================
# Shared Tools
# =====================================================================

def get_flight_info(origin: str, dest: str) -> List[Dict[str, Any]]:
    """Tool: Searches available flights."""
    return [
        {"flight_no": "AI-101", "price": 400, "duration": "2h 15m"},
        {"flight_no": "6E-202", "price": 250, "duration": "2h 30m"}
    ]

def book_flight_ticket(flight_no: str, passenger_name: str) -> str:
    """Tool: Books a specific flight."""
    return f"CONFIRMED: PNR #XYZ789 for {passenger_name} on {flight_no}"


# =====================================================================
# Pattern 1: Single-Step Function Calling (LLM + JSON Tool Schema)
# =====================================================================

def run_single_step_function_calling(user_prompt: str):
    print("=" * 60)
    print("PATTERN 1: Single-Step Function Calling")
    print("=" * 60)
    print(f"User Prompt: '{user_prompt}'")
    
    # 1. LLM receives prompt and generates a single structured tool call JSON
    simulated_llm_output = {
        "function_call": {
            "name": "get_flight_info",
            "arguments": {"origin": "DEL", "dest": "BLR"}
        }
    }
    print(f"LLM Tool Call JSON Output: {json.dumps(simulated_llm_output)}")

    # 2. Host runtime parses JSON and executes function ONCE
    func_name = simulated_llm_output["function_call"]["name"]
    args = simulated_llm_output["function_call"]["arguments"]
    
    if func_name == "get_flight_info":
        result = get_flight_info(**args)
        print(f"Host Execution Result: {result}")
    
    # 3. System terminates after single execution
    print("--> Notice: Execution ends immediately after 1 tool call. No planning loop or follow-up booking!\n")


# =====================================================================
# Pattern 2: True Autonomous Agent Executor (Control Loop)
# =====================================================================

class AgentExecutorRuntime:
    """
    Host loop that manages multi-turn decision iterations, memory persistence,
    and automatic tool chaining until final goal criteria are met.
    """
    def __init__(self, max_turns: int = 5):
        self.max_turns = max_turns
        self.memory_scratchpad = []

    def run_agent_loop(self, goal: str):
        print("=" * 60)
        print("PATTERN 2: True Autonomous Agent Executor")
        print("=" * 60)
        print(f"Autonomous Goal: '{goal}'\n")

        turn = 1
        goal_met = False
        
        # Iterative Control Loop (Decide -> Act -> Observe -> Adapt)
        while turn <= self.max_turns and not goal_met:
            print(f"--- Turn {turn} ---")
            
            if turn == 1:
                # Step 1: Decision to search flights
                thought = "I must first search for available flights between Delhi and Bangalore."
                action = {"tool": "get_flight_info", "args": {"origin": "DEL", "dest": "BLR"}}
                print(f"THOUGHT: {thought}")
                print(f"ACTION: Call {action['tool']} with {action['args']}")
                
                obs = get_flight_info(**action['args'])
                print(f"OBSERVATION: {obs}")
                
                self.memory_scratchpad.append({"turn": 1, "thought": thought, "obs": obs})
            
            elif turn == 2:
                # Step 2: Decision to pick cheapest flight (6E-202 at $250) and call booking tool
                thought = "Flight 6E-202 is the cheapest at $250. Now I will proceed to book it."
                action = {"tool": "book_flight_ticket", "args": {"flight_no": "6E-202", "passenger_name": "Rajesh"}}
                print(f"THOUGHT: {thought}")
                print(f"ACTION: Call {action['tool']} with {action['args']}")
                
                obs = book_flight_ticket(**action['args'])
                print(f"OBSERVATION: {obs}")
                
                self.memory_scratchpad.append({"turn": 2, "thought": thought, "obs": obs})
            
            elif turn == 3:
                # Step 3: Termination Check
                thought = "Flight is successfully booked. I have fulfilled all sub-goals."
                print(f"THOUGHT: {thought}")
                print("FINAL RESPONSE: 'Your flight 6E-202 from Delhi to Bangalore has been booked! PNR #XYZ789.'")
                goal_met = True
            
            turn += 1

        print("\n--> Autonomous control loop successfully sequenced multiple tools to complete goal!\n")


if __name__ == "__main__":
    run_single_step_function_calling("Check flights from Delhi to Bangalore.")
    
    agent_executor = AgentExecutorRuntime()
    agent_executor.run_agent_loop("Find the cheapest flight from Delhi to Bangalore and book it for Rajesh.")
