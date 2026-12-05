"""
02_cost_optimization_and_caching.py
-----------------------------------
Demonstrates:
1. Prompt Caching (Avoiding re-computation for identical prompts).
2. Token Budgeting & Truncation strategies.
3. Cost Calculation per 1K Tokens ($0.0015 input / $0.002 output).
"""

import hashlib
from typing import Dict, Any

class PromptCache:
    def __init__(self):
        self.cache: Dict[str, str] = {}

    def _hash_prompt(self, prompt: str) -> str:
        return hashlib.sha256(prompt.strip().encode("utf-8")).hexdigest()

    def get(self, prompt: str) -> str:
        return self.cache.get(self._hash_prompt(prompt))

    def set(self, prompt: str, response: str):
        self.cache[self._hash_prompt(prompt)] = response

class CostCalculator:
    PRICE_PER_1K_INPUT = 0.0015
    PRICE_PER_1K_OUTPUT = 0.0020

    @classmethod
    def compute_cost(cls, input_tokens: int, output_tokens: int) -> float:
        cost = (input_tokens / 1000.0 * cls.PRICE_PER_1K_INPUT) + (output_tokens / 1000.0 * cls.PRICE_PER_1K_OUTPUT)
        return round(cost, 6)

def run_demo():
    print("=== Module 5: Cost Optimization & Caching Demo ===")
    cache = PromptCache()
    prompt = "Summarize corporate policy on remote work."

    if not cache.get(prompt):
        print("[Cache MISS] Executing API Call to LLM...")
        llm_output = "Remote work policy: Employees may work up to 3 days remotely per week."
        cache.set(prompt, llm_output)

    cached_res = cache.get(prompt)
    if cached_res:
        print(f"[Cache HIT] Returned cached response: '{cached_res}'")

    cost = CostCalculator.compute_cost(input_tokens=1500, output_tokens=300)
    print(f"Estimated Call Cost: ${cost:.6f}")

if __name__ == "__main__":
    run_demo()
