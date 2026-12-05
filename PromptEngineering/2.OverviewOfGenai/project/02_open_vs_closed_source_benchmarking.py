"""
02_open_vs_closed_source_benchmarking.py
-----------------------------------------
Demonstrates:
1. Benchmarking Open-Source vs Closed-Source LLMs.
2. Trade-off Analysis: Cost per 1M tokens, Latency, Parameter Count, and Privacy.
3. SLM (Small Language Model) vs LLM Routing decision logic.
"""

from typing import Dict, Any

MODELS_DATABASE = {
    "GPT-4o": {"type": "Closed-Source", "params_b": 1800, "cost_1m": 5.0, "latency_ms": 450, "accuracy_score": 92.5},
    "Claude-3.5-Sonnet": {"type": "Closed-Source", "params_b": 1000, "cost_1m": 3.0, "latency_ms": 400, "accuracy_score": 93.1},
    "LLaMA-3.1-70B": {"type": "Open-Source", "params_b": 70, "cost_1m": 0.8, "latency_ms": 250, "accuracy_score": 88.4},
    "Phi-3-Mini-3.8B": {"type": "Open-Source (SLM)", "params_b": 3.8, "cost_1m": 0.05, "latency_ms": 80, "accuracy_score": 78.2},
}

class ModelEvaluator:
    @staticmethod
    def recommend_model(budget_sensitive: bool, latency_critical: bool, high_accuracy: bool) -> str:
        if high_accuracy and not budget_sensitive:
            return "Claude-3.5-Sonnet"
        elif latency_critical and budget_sensitive:
            return "Phi-3-Mini-3.8B"
        else:
            return "LLaMA-3.1-70B"

def run_demo():
    print("=== Module 2: Open vs Closed-Source Model Benchmarks ===")
    print(f"{'Model Name':<20} | {'Type':<18} | {'Params(B)':<10} | {'Cost/1M($)':<10} | {'Accuracy':<10}")
    print("-" * 75)
    for name, m in MODELS_DATABASE.items():
        print(f"{name:<20} | {m['type']:<18} | {m['params_b']:<10} | {m['cost_1m']:<10} | {m['accuracy_score']:<10}")

    rec = ModelEvaluator.recommend_model(budget_sensitive=True, latency_critical=True, high_accuracy=False)
    print("")
    print(f"Recommendation for Edge Application: {rec}")

if __name__ == "__main__":
    run_demo()
