"""
03_production_resilience_retries_fallbacks.py
----------------------------------------------
Demonstrates:
1. Exponential Backoff Retries with Jitter.
2. Fallback Model Cascade (Primary LLM -> Secondary LLM -> Local Fallback).
3. Production Error Handling for API Rate Limits (429) & Timeouts.
"""

import time
import random
from typing import Dict, Any

class ResilientLLMPipeline:
    def __init__(self, primary_model: str = "gpt-4o", fallback_model: str = "gpt-3.5-turbo"):
        self.primary_model = primary_model
        self.fallback_model = fallback_model

    def _call_model_api(self, model: str, prompt: str) -> str:
        r = random.random()
        if r < 0.3:
            raise TimeoutError("504 Gateway Timeout")
        elif r < 0.5:
            raise ConnectionError("429 Too Many Requests")
        return f"Successful output from [{model}] for prompt: '{prompt}'"

    def execute_with_resilience(self, prompt: str, max_retries: int = 2) -> str:
        print(f"=== Resilient API Pipeline for Primary: {self.primary_model} ===")
        
        for attempt in range(1, max_retries + 1):
            try:
                print(f"  Attempt {attempt} on Primary ({self.primary_model})...")
                return self._call_model_api(self.primary_model, prompt)
            except Exception as e:
                backoff = (2 ** attempt) * 0.05 + random.uniform(0, 0.02)
                print(f"    -> Error: {e}. Retrying in {backoff:.2f}s...")
                time.sleep(backoff)

        print(f"[Primary Failed] Triggering Fallback Model: {self.fallback_model}...")
        try:
            return self._call_model_api(self.fallback_model, prompt)
        except Exception as e:
            return f"[Emergency Fallback] System temporarily busy. Please retry shortly."

def run_demo():
    print("=== Module 5: Production Resilience & Retries Demo ===")
    pipeline = ResilientLLMPipeline()
    result = pipeline.execute_with_resilience("Generate quarterly revenue summary")
    print(f"Deliverable Output: {result}")

if __name__ == "__main__":
    run_demo()
