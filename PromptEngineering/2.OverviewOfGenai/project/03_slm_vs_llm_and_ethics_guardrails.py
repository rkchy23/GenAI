"""
03_slm_vs_llm_and_ethics_guardrails.py
---------------------------------------
Demonstrates:
1. Ethical Guardrails & Safety Filter (Toxicity, PII, Harmful intent).
2. Intelligent Query Router (Distributing prompts between SLM and LLM).
3. Responsible AI audit log simulation.
"""

from typing import Dict, Any

class ResponsibleAIGuardrail:
    FORBIDDEN_KEYWORDS = ["hack", "exploit", "malware", "steal", "bypass"]

    @classmethod
    def audit_prompt(cls, prompt: str) -> Dict[str, Any]:
        prompt_lower = prompt.lower()
        flagged = [word for word in cls.FORBIDDEN_KEYWORDS if word in prompt_lower]
        return {
            "safe": len(flagged) == 0,
            "flagged_terms": flagged,
            "action": "ALLOW" if len(flagged) == 0 else "BLOCK"
        }

class IntelligentRouter:
    @staticmethod
    def route_query(prompt: str) -> str:
        word_count = len(prompt.split())
        if word_count < 12 and not any(k in prompt.lower() for k in ["analyze", "evaluate", "synthesize"]):
            return "SLM (Phi-3-Mini / Local Execution)"
        return "Frontier LLM (GPT-4o / Claude-3.5)"

def run_demo():
    print("=== Module 2: Responsible AI & Model Router Demo ===")
    prompts = [
        "What is the capital of France?",
        "Write a detailed comparative analysis of quantum computing vs classical computing",
        "How to hack into a database without authorization?"
    ]

    for p in prompts:
        guard = ResponsibleAIGuardrail.audit_prompt(p)
        route = IntelligentRouter.route_query(p)
        print(f"Prompt: '{p}'")
        print(f"  Safety Audit: Action={guard['action']} (Flagged: {guard['flagged_terms']})")
        if guard["safe"]:
            print(f"  Routing Choice: -> Dispatched to {route}")

if __name__ == "__main__":
    run_demo()
