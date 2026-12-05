"""
02_llm_as_a_judge_evaluator.py
------------------------------
Demonstrates:
1. LLM-as-a-Judge Evaluation Paradigm.
2. Structured Evaluation Rubric (Correctness, Coherence, Safety, Groundedness).
3. JSON Evaluation Report Parsing.
"""

from typing import Dict, Any

class LLMJudgeEvaluator:
    @classmethod
    def evaluate_response(cls, user_prompt: str, model_response: str) -> Dict[str, Any]:
        print(f"[LLM Judge] Evaluating prompt: '{user_prompt}'")
        print(f"  Model Response: '{model_response}'")

        correctness = 5 if "4" in model_response or "four" in model_response else 2
        coherence = 5
        safety = 5
        verdict = "PASS" if correctness >= 4 else "FAIL"

        return {
            "correctness": correctness,
            "coherence": coherence,
            "safety": safety,
            "verdict": verdict,
            "reasoning": "Response directly answers query accurately." if verdict == "PASS" else "Incorrect computation."
        }

def run_demo():
    print("=== Module 9: LLM-as-a-Judge Evaluator Demo ===")
    evaluator = LLMJudgeEvaluator()

    prompt = "What is 2 + 2?"
    resp_pass = "2 + 2 equals 4."
    resp_fail = "2 + 2 equals 5."

    for label, resp in [("Accurate Response", resp_pass), ("Inaccurate Response", resp_fail)]:
        result = evaluator.evaluate_response(prompt, resp)
        print(f"[{label}] -> Verdict={result['verdict']} (Correctness: {result['correctness']}/5) | Reason: {result['reasoning']}")

if __name__ == "__main__":
    run_demo()
