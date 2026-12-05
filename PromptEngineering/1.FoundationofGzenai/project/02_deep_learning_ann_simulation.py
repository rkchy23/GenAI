"""
02_deep_learning_ann_simulation.py
-----------------------------------
Demonstrates:
1. Artificial Neural Network (ANN) Forward Pass logic.
2. Activation Functions: ReLU, Sigmoid, and Softmax.
3. Dense Layer Matrix Multiplication and Bias Addition.
"""

import math
from typing import List

def relu(x: float) -> float:
    return max(0.0, x)

def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-max(-500.0, min(500.0, x))))

def softmax(logits: List[float]) -> List[float]:
    exp_vals = [math.exp(v - max(logits)) for v in logits]
    sum_exp = sum(exp_vals)
    return [v / sum_exp for v in exp_vals]

class DenseLayer:
    def __init__(self, weights: List[List[float]], biases: List[float], activation: str = "relu"):
        self.weights = weights
        self.biases = biases
        self.activation = activation

    def forward(self, inputs: List[float]) -> List[float]:
        outputs = []
        for w_row, b in zip(self.weights, self.biases):
            z = sum(i * w for i, w in zip(inputs, w_row)) + b
            if self.activation == "relu":
                outputs.append(relu(z))
            elif self.activation == "sigmoid":
                outputs.append(sigmoid(z))
            else:
                outputs.append(z)
        return outputs

def run_demo():
    print("=== Module 1: Deep Learning & Neural Network Simulation ===")
    
    w1 = [[0.5, -0.2], [0.8, 0.1], [-0.3, 0.9]]
    b1 = [0.1, 0.0, -0.1]
    layer1 = DenseLayer(w1, b1, activation="relu")

    w2 = [[0.2, 0.7, -0.5], [-0.1, 0.4, 0.8]]
    b2 = [0.0, 0.2]
    layer2 = DenseLayer(w2, b2, activation="linear")

    input_data = [1.0, 2.0]
    h1 = layer1.forward(input_data)
    logits = layer2.forward(h1)
    probs = softmax(logits)

    print(f"Input Vector:  {input_data}")
    print(f"Hidden Layer 1 (ReLU): {h1}")
    print(f"Output Logits: {logits}")
    print(f"Softmax Probabilities: {[round(p, 4) for p in probs]}")

if __name__ == "__main__":
    run_demo()
