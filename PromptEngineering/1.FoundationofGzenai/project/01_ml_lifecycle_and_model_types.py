"""
01_ml_lifecycle_and_model_types.py
----------------------------------
Demonstrates:
1. End-to-End Machine Learning Lifecycle (Problem Def -> Data Prep -> Feature Eng -> Training -> Evaluation -> Deployment).
2. Supervised, Unsupervised, and Reinforcement Learning paradigms.
3. Transition from traditional ML to Generative AI model architectures.
"""

import math
import random
from typing import List, Dict, Any

# 1. Supervised Learning Simulation (Linear & Classification)
class SupervisedMLSimulator:
    def __init__(self):
        self.w = 2.5
        self.b = 1.0

    def predict(self, x: float) -> float:
        return self.w * x + self.b

    def evaluate_dataset(self, data: List[tuple]) -> float:
        total_loss = 0.0
        for x, y_true in data:
            y_pred = self.predict(x)
            loss = (y_pred - y_true) ** 2
            total_loss += loss
        return total_loss / len(data)

# 2. Unsupervised Learning Simulation (K-Means Clustering)
class UnsupervisedClusteringSimulator:
    def __init__(self, k: int = 2):
        self.k = k

    def cluster_points(self, points: List[float]) -> Dict[int, List[float]]:
        centroids = [min(points), max(points)]
        clusters = {0: [], 1: []}
        for p in points:
            dist0 = abs(p - centroids[0])
            dist1 = abs(p - centroids[1])
            if dist0 < dist1:
                clusters[0].append(p)
            else:
                clusters[1].append(p)
        return clusters

# 3. Reinforcement Learning Simulation (Q-Learning Agent Loop)
class RLAgentSimulator:
    def __init__(self):
        self.state = "State_Start"

    def step(self, action: str) -> tuple:
        if action == "FORWARD":
            if self.state == "State_Start":
                self.state = "State_Mid"
                return self.state, 1.0, False
            elif self.state == "State_Mid":
                self.state = "State_Goal"
                return self.state, 10.0, True
        return self.state, 0.0, False

def run_demo():
    print("=== Module 1: ML Lifecycle & Learning Paradigms Demo ===")
    
    # Supervised
    s_model = SupervisedMLSimulator()
    sample_data = [(1.0, 3.5), (2.0, 6.0), (3.0, 8.5)]
    mse = s_model.evaluate_dataset(sample_data)
    print(f"\n[Supervised ML] MSE Loss on sample dataset: {mse:.4f}")

    # Unsupervised
    u_model = UnsupervisedClusteringSimulator(k=2)
    data_points = [1.2, 1.5, 1.8, 8.9, 9.2, 9.5]
    clusters = u_model.cluster_points(data_points)
    print(f"[Unsupervised Clustering] Cluster 0: {clusters[0]}, Cluster 1: {clusters[1]}")

    # Reinforcement Learning
    rl_agent = RLAgentSimulator()
    print("\n[Reinforcement Learning] Agent Step Simulation:")
    state, reward, done = rl_agent.step("FORWARD")
    print(f"  Step 1: State={state}, Reward={reward}")
    state, reward, done = rl_agent.step("FORWARD")
    print(f"  Step 2: State={state}, Reward={reward}, Goal Achieved={done}")

if __name__ == "__main__":
    run_demo()
