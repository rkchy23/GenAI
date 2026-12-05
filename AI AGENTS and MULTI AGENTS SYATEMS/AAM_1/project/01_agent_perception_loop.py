"""
01_agent_perception_loop.py
---------------------------
Demonstrates:
1. The 4-stage Agent Cognitive Loop (Perception -> Reasoning -> Action -> Feedback).
2. Continuous environment observation and goal tracking.
"""

import time
from typing import Dict, Any

class SimpleVacuumAgent:
    def __init__(self, goal_location: str = "Room_B"):
        self.location = "Room_A"
        self.goal_location = goal_location
        self.dirt_status = {"Room_A": True, "Room_B": True}
        self.history = []

    def perceive() -> Dict[str, Any]:
        """Stage 1: Perception - Sensing the environment state."""
        return {
            "current_location": self.location,
            "is_dirty": self.dirt_status[self.location]
        }

    def reason(self, perception: Dict[str, Any]) -> str:
        """Stage 2: Reasoning & Planning - Deciding the next action."""
        if perception["is_dirty"]:
            return "CLEAN"
        elif self.location != self.goal_location:
            return "MOVE_RIGHT"
        else:
            return "IDLE"

    def act(self, action: str):
        """Stage 3: Action Execution - Acting on the world."""
        print(f"[Act] Executing action: '{action}' at {self.location}")
        if action == "CLEAN":
            self.dirt_status[self.location] = False
        elif action == "MOVE_RIGHT":
            self.location = "Room_B"

    def feedback(self, action: str):
        """Stage 4: Feedback & Evaluation - Checking action outcome."""
        current_state = self.perceive()
        print(f"[Feedback] Post-action state: Location={current_state['current_location']}, Dirty={current_state['is_dirty']}\n")
        self.history.append({"action": action, "state": current_state})

    def run_loop(self, max_steps: int = 5):
        print(f"=== Starting Agent Perception Loop (Goal: Clean & reach {self.goal_location}) ===")
        step = 0
        while step < max_steps:
            step += 1
            print(f"--- Step {step} ---")
            p = self.perceive()
            a = self.reason(p)
            if a == "IDLE":
                print("Goal accomplished. Agent entering IDLE state.")
                break
            self.act(a)
            self.feedback(a)
            time.sleep(0.1)

if __name__ == "__main__":
    agent = SimpleVacuumAgent(goal_location="Room_B")
    agent.run_loop()
