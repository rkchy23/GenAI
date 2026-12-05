"""
03_genai_hyperparameters_and_decoding.py
-----------------------------------------
Demonstrates:
1. GenAI Hyperparameters: Temperature scaling, Top-K, Top-P (Nucleus) sampling.
2. Token decoding probability distributions.
3. Ethical trade-offs: Creativity vs Consistency in text generation.
"""

import math
from typing import List, Tuple

def apply_temperature(logits: List[float], temperature: float = 1.0) -> List[float]:
    if temperature <= 0.0001:
        max_idx = logits.index(max(logits))
        return [1.0 if i == max_idx else 0.0 for i in range(len(logits))]
    scaled = [l / temperature for l in logits]
    exp_vals = [math.exp(v - max(scaled)) for v in scaled]
    total = sum(exp_vals)
    return [v / total for v in exp_vals]

def top_k_top_p_filter(vocab: List[str], probs: List[float], top_k: int = 3, top_p: float = 0.9) -> List[Tuple[str, float]]:
    paired = sorted(zip(vocab, probs), key=lambda x: x[1], reverse=True)
    filtered = paired[:top_k]
    cum_prob = 0.0
    nucleus = []
    for item, p in filtered:
        nucleus.append((item, p))
        cum_prob += p
        if cum_prob >= top_p:
            break
    return nucleus

def run_demo():
    print("=== Module 1: GenAI Hyperparameters & Decoding Simulation ===")
    vocab = ["Paris", "London", "Berlin", "Madrid", "Rome"]
    raw_logits = [4.5, 3.8, 2.1, 1.0, 0.5]

    for temp in [0.2, 0.7, 1.5]:
        probs = apply_temperature(raw_logits, temperature=temp)
        filtered = top_k_top_p_filter(vocab, probs, top_k=3, top_p=0.85)
        print(f"Temp={temp} -> Distribution: {[round(p, 4) for p in probs]}")
        print(f"  Top Candidates: {filtered}")

if __name__ == "__main__":
    run_demo()
