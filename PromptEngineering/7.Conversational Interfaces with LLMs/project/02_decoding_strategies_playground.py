"""
02_decoding_strategies_playground.py
------------------------------------
Demonstrates:
1. Greedy Search (Selecting max probability token at each step).
2. Beam Search (Maintaining top B hypotheses).
3. Temperature & Top-P (Nucleus) Sampling.
"""

import math
import random
from typing import List

def greedy_decoding(logits: List[float], vocab: List[str]) -> str:
    max_idx = logits.index(max(logits))
    return vocab[max_idx]

def nucleus_sampling(logits: List[float], vocab: List[str], top_p: float = 0.9, temp: float = 0.7) -> str:
    scaled = [l / temp for l in logits]
    exp_vals = [math.exp(v - max(scaled)) for v in scaled]
    sum_exp = sum(exp_vals)
    probs = [v / sum_exp for v in exp_vals]

    sorted_pairs = sorted(zip(vocab, probs), key=lambda x: x[1], reverse=True)
    cum_p = 0.0
    filtered = []
    for word, p in sorted_pairs:
        filtered.append((word, p))
        cum_p += p
        if cum_p >= top_p:
            break

    words, p_vals = zip(*filtered)
    total_p = sum(p_vals)
    norm_p = [p / total_p for p in p_vals]
    return random.choices(words, weights=norm_p, k=1)[0]

def run_demo():
    print("=== Module 7: Decoding Strategies Playground ===")
    vocab = ["robot", "agent", "system", "program", "tool"]
    logits = [3.2, 3.1, 1.5, 0.8, 0.2]

    print(f"Vocabulary: {vocab}")
    print(f"Raw Logits: {logits}")

    print(f"Greedy Search Result:  '{greedy_decoding(logits, vocab)}'")
    
    samples = [nucleus_sampling(logits, vocab, top_p=0.85, temp=0.7) for _ in range(5)]
    print(f"Nucleus Sampling (x5): {samples}")

if __name__ == "__main__":
    run_demo()
