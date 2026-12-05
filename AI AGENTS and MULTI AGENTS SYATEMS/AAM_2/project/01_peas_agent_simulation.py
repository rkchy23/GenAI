"""
01_peas_agent_simulation.py

Demonstrates and compares 3 agent paradigms in Python:
1. Simple Reflex Agent: Automated Streetlight (demonstrating flicker flaw).
2. Model-Based Reflex Agent: Sun Glare Highway Driver (demonstrating state memory rescue).
3. Utility-Based Agent: Flight Selection Optimization (evaluating trade-offs).
"""

import time
from typing import List, Dict, Any


# =====================================================================
# 1. Simple Reflex Agent: Automated Streetlight
# =====================================================================

class SimpleReflexStreetlight:
    """
    Stateless agent operating purely on current lux percept.
    Condition-Action Rules:
    - IF lux < 50 THEN ON
    - IF lux >= 50 THEN OFF
    """
    def __init__(self):
        self.light_state = "OFF"

    def perceive_and_act(self, ambient_lux: float) -> str:
        # Direct IF-THEN rule evaluation without memory
        if ambient_lux < 50.0:
            self.light_state = "ON"
        else:
            self.light_state = "OFF"
        return self.light_state


def run_streetlight_demo():
    print("=" * 60)
    print("DEMO 1: Simple Reflex Agent (Automated Streetlight)")
    print("=" * 60)
    agent = SimpleReflexStreetlight()
    
    # Environment sensor readings over time (simulating cloud passing)
    lux_readings = [100.0, 100.0, 35.0, 100.0, 40.0, 100.0]
    
    for idx, lux in enumerate(lux_readings, 1):
        state = agent.perceive_and_act(lux)
        print(f"Time t={idx}s | Sensor Lux: {lux:5.1f} | Lamp State: {state}")
    print("--> Notice the 'flicker' behavior due to lack of historical state!\n")


# =====================================================================
# 2. Model-Based Reflex Agent: Sun Glare Driver
# =====================================================================

class ModelBasedDriverAgent:
    """
    Stateful agent maintaining an internal world model.
    Remembers recent lead car position/speed to prevent dangerous acceleration
    when glare temporarily blinds the optical sensors.
    """
    def __init__(self):
        # Internal World Model State
        self.memory_lead_car_present = False
        self.memory_lead_car_speed = 0.0
        self.memory_last_distance = 0.0

    def perceive_and_act(self, sensor_blinded: bool, current_percept_car_detected: bool, current_speed: float) -> str:
        if not sensor_blinded and current_percept_car_detected:
            # Sensors clear: update internal world state
            self.memory_lead_car_present = True
            self.memory_lead_car_speed = current_speed
            self.memory_last_distance = 15.0  # meters
            action = "MAINTAIN_DISTANCE (15m)"
        elif sensor_blinded:
            # Sensors blinded by glare! Evaluate internal model memory:
            if self.memory_lead_car_present:
                action = f"HOLD_SPEED (Lead car inferred present at {self.memory_lead_car_speed} mph from memory)"
            else:
                action = "CRUISE"
        else:
            self.memory_lead_car_present = False
            action = "CRUISE"

        return action


def run_driver_demo():
    print("=" * 60)
    print("DEMO 2: Model-Based Reflex Agent (Sun Glare Highway Driver)")
    print("=" * 60)
    agent = ModelBasedDriverAgent()
    
    timesteps = [
        {"time": "t=1s", "glare": False, "car_detected": True, "speed": 60.0},
        {"time": "t=2s", "glare": False, "car_detected": True, "speed": 60.0},
        {"time": "t=3s (SUN GLARE!)", "glare": True, "car_detected": False, "speed": 60.0},
        {"time": "t=4s (SUN GLARE!)", "glare": True, "car_detected": False, "speed": 60.0},
        {"time": "t=5s", "glare": False, "car_detected": True, "speed": 60.0},
    ]

    for step in timesteps:
        act = agent.perceive_and_act(step["glare"], step["car_detected"], step["speed"])
        print(f"Time: {step['time']:20s} | Sensor Output: {str(step['car_detected']):5s} | Action: {act}")
    print("--> Internal state memory prevents dangerous acceleration during sensor glare!\n")


# =====================================================================
# 3. Utility-Based Agent: AI Travel Booking
# =====================================================================

class UtilityTravelAgent:
    """
    Evaluates candidate flight states using a weighted Utility Function:
    U(s) = (100 - Price/15) + (50 - LayoverHours * 10) + (Rating * 10)
    """
    def __init__(self, weight_price: float = 1.0, weight_time: float = 1.0):
        self.w_price = weight_price
        self.w_time = weight_time

    def calculate_utility(self, flight: Dict[str, Any]) -> float:
        price_penalty = (flight["price"] / 15.0) * self.w_price
        layover_penalty = (flight["layover_hours"] * 10.0) * self.w_time
        rating_bonus = flight["rating"] * 10.0
        
        utility_score = (100.0 - price_penalty) + (50.0 - layover_penalty) + rating_bonus
        return round(utility_score, 2)

    def select_best_flight(self, flights: List[Dict[str, Any]]) -> Dict[str, Any]:
        best_flight = None
        max_utility = -float("inf")

        for f in flights:
            score = self.calculate_utility(f)
            f["utility_score"] = score
            if score > max_utility:
                max_utility = score
                best_flight = f

        return best_flight


def run_utility_demo():
    print("=" * 60)
    print("DEMO 3: Utility-Based Agent (Travel Flight Selection)")
    print("=" * 60)
    
    candidate_flights = [
        {"id": "Flight A", "price": 1200, "layover_hours": 0, "rating": 4.8},
        {"id": "Flight B", "price": 450, "layover_hours": 6, "rating": 3.2},
        {"id": "Flight C", "price": 750, "layover_hours": 1, "rating": 4.2},
    ]

    print("Candidate Flight Options:")
    for f in candidate_flights:
        print(f" - {f['id']}: Price=${f['price']}, Layovers={f['layover_hours']}h, Rating={f['rating']}/5")

    # Standard Agent Evaluation
    agent = UtilityTravelAgent()
    best = agent.select_best_flight(candidate_flights)

    print("\nCalculated Utility Scores:")
    for f in candidate_flights:
        print(f" - {f['id']}: Utility Score = {f['utility_score']}")

    print(f"\n--> Selected Optimal Utility Choice: {best['id']} with Score {best['utility_score']}\n")


if __name__ == "__main__":
    run_streetlight_demo()
    run_driver_demo()
    run_utility_demo()
