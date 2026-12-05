"""
03_prompt_ab_testing_and_benchmarking.py
-----------------------------------------
Demonstrates:
1. Automated Prompt A/B Testing Framework.
2. Comparing Prompt Version A vs Prompt Version B across test datasets.
3. Latency, Token Cost, and Accuracy Performance Benchmarking.
"""

from typing import List, Dict, Any

class PromptABTester:
    def __init__(self, prompt_a: str, prompt_b: str):
        self.prompt_a = prompt_a
        self.prompt_b = prompt_b

    def run_benchmark(self, test_cases: List[str]) -> Dict[str, Any]:
        results_a = []
        results_b = []

        for case in test_cases:
            results_a.append({"cost": 0.0002, "latency_ms": 120, "score": 4.5})
            results_b.append({"cost": 0.0008, "latency_ms": 350, "score": 4.9})

        avg_score_a = sum(r['score'] for r in results_a) / len(results_a)
        avg_score_b = sum(r['score'] for r in results_b) / len(results_b)

        return {
            "Prompt_A": {"avg_score": round(avg_score_a, 2), "total_cost": round(sum(r['cost'] for r in results_a), 6), "avg_latency_ms": 120},
            "Prompt_B": {"avg_score": round(avg_score_b, 2), "total_cost": round(sum(r['cost'] for r in results_b), 6), "avg_latency_ms": 350},
            "winner": "Prompt_B (Higher Accuracy)" if avg_score_b > avg_score_a else "Prompt_A (Cost-effective)"
        }

def run_demo():
    print("=== Module 9: Prompt A/B Testing & Benchmarking Demo ===")
    prompt_a = "Answer concisely: {query}"
    prompt_b = "Think step-by-step and provide detailed analysis: {query}"

    tester = PromptABTester(prompt_a, prompt_b)
    test_queries = [
        "Explain quantum entanglement",
        "Summarize French Revolution",
        "How do transformers work in NLP?"
    ]

    benchmark = tester.run_benchmark(test_queries)
    print("--- A/B Benchmark Results ---")
    print(f"Prompt A (Short): Score={benchmark['Prompt_A']['avg_score']}/5 | Latency={benchmark['Prompt_A']['avg_latency_ms']}ms | Cost=${benchmark['Prompt_A']['total_cost']}")
    print(f"Prompt B (CoT):   Score={benchmark['Prompt_B']['avg_score']}/5 | Latency={benchmark['Prompt_B']['avg_latency_ms']}ms | Cost=${benchmark['Prompt_B']['total_cost']}")
    print(f"Recommendation: {benchmark['winner']}")

if __name__ == "__main__":
    run_demo()
