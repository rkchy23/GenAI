"""
02_bdi_and_layered_hybrid_agent.py
----------------------------------
Implementation of Belief-Desire-Intention (BDI) and Layered (Hybrid) Architectures.
"""

class BDIAgent:
    """
    Belief-Desire-Intention (BDI) Architecture.
    - Beliefs: Knowledge/State about the world
    - Desires: High-level goals
    - Intentions: Committed plans being executed
    """
    def __init__(self):
        self.beliefs = {
            "battery_level": 85,
            "victim_found": True,
            "victim_location": "Sector_B",
            "path_blocked": False
        }
        self.desires = ["rescue_victim", "recharge_battery", "patrol_area"]
        self.intentions = []

    def deliberate(self):
        print("\n[BDI Agent] Deliberating Desires -> Intentions based on Beliefs...")
        # Priority rule reasoning
        if self.beliefs["battery_level"] < 20:
            selected_goal = "recharge_battery"
            plan = ["locate_charger", "dock_and_charge"]
        elif self.beliefs["victim_found"]:
            selected_goal = "rescue_victim"
            plan = [f"go_to_{self.beliefs['victim_location']}", "stabilize_victim", "transport_to_base"]
        else:
            selected_goal = "patrol_area"
            plan = ["move_to_next_waypoint"]

        self.intentions = {"goal": selected_goal, "plan": plan}
        print(f"  [Chosen Intention]: Goal = '{selected_goal}', Plan = {plan}")

    def execute(self):
        print("[BDI Agent] Executing Committed Intention Plan...")
        plan = self.intentions.get("plan", [])
        for step in list(plan):
            # Dynamic belief check during execution
            if step == "go_to_Sector_B" and self.beliefs.get("path_blocked"):
                print("  [Event]: Belief updated! Path is blocked. Triggering local replan...")
                plan.insert(0, "clear_debris")
            print(f"  -> Executing action: {step}")
        print("[BDI Agent] Intention successfully fulfilled!")


class LayeredHybridAgent:
    """
    Layered (Hybrid) Architecture:
    - Layer 0 (Reactive): Low-level reflexes / Safety brakes
    - Layer 1 (Behavioral/Sequencer): Routine sub-routines & execution
    - Layer 2 (Deliberative): High-level strategy & route planning
    """
    def __init__(self):
        self.state = {"speed": 60, "obstacle_distance": 50, "route": ["A", "B", "C"]}

    def process_sensor_input(self, obstacle_dist):
        self.state["obstacle_distance"] = obstacle_dist
        print(f"\n[Layered Hybrid Agent] Sensor Update: Obstacle Distance = {obstacle_dist}m")

        # Layer 0 Check: Reactive Reflex (Instant emergency override)
        if obstacle_dist < 10:
            print("  [Layer 0 - REACTIVE INSTINCT]: EMERGENCY BRAKE APPLIED! Speed set to 0.")
            self.state["speed"] = 0
            return "REACTIVE_OVERRIDE"

        # Layer 1 Check: Behavioral Script (Routine lane control)
        elif obstacle_dist < 30:
            print("  [Layer 1 - BEHAVIORAL ROUTINE]: Obstacle near. Initiating tactical lane change routine.")
            self.state["speed"] = 30
            return "BEHAVIORAL_TACTIC"

        # Layer 2 Check: Deliberative Strategy (High-level navigation)
        else:
            print("  [Layer 2 - DELIBERATIVE STRATEGIST]: Highway clear. Cruising on long-term route:", self.state["route"])
            self.state["speed"] = 60
            return "DELIBERATIVE_STRATEGY"


if __name__ == "__main__":
    print("=" * 60)
    print("BDI & LAYERED HYBRID AGENT ARCHITECTURES")
    print("=" * 60)

    # 1. BDI Simulation
    bdi = BDIAgent()
    bdi.deliberate()
    bdi.execute()

    # 2. Layered Hybrid Simulation
    hybrid = LayeredHybridAgent()
    hybrid.process_sensor_input(obstacle_dist=50) # Clear road -> Deliberative
    hybrid.process_sensor_input(obstacle_dist=25) # Slow down -> Behavioral
    hybrid.process_sensor_input(obstacle_dist=5)  # Sudden obstacle -> Reactive emergency
