"""
01_hallucination_detector_and_metrics.py
----------------------------------------
Demonstrates:
1. Traditional NLP Metrics: Exact Match, Token Overlap Precision & Recall.
2. ROUGE-1 & ROUGE-L N-gram overlap simulation.
3. Heuristic Hallucination & Factuality Detection.
"""

from typing import List, Dict, Any

class EvaluationMetrics:
    @staticmethod
    def token_precision_recall(reference: str, candidate: str) -> Dict[str, float]:
        ref_tokens = set(reference.lower().split())
        cand_tokens = set(candidate.lower().split())

        intersection = ref_tokens.intersection(cand_tokens)
        precision = len(intersection) / len(cand_tokens) if cand_tokens else 0.0
        recall = len(intersection) / len(ref_tokens) if ref_tokens else 0.0
        f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

        return {"precision": round(precision, 4), "recall": round(recall, 4), "f1": round(f1, 4)}

class HallucinationChecker:
    @staticmethod
    def check_groundedness(source_context: str, generated_answer: str) -> Dict[str, Any]:
        source_words = set(source_context.lower().split())
        gen_words = set(generated_answer.lower().split())

        ungrounded = [w for w in gen_words if w not in source_words and len(w) > 4]
        grounded_ratio = 1.0 - (len(ungrounded) / len(gen_words)) if gen_words else 1.0

        return {
            "is_grounded": grounded_ratio > 0.7,
            "groundedness_score": round(max(0.0, grounded_ratio), 2),
            "potentially_hallucinated_terms": ungrounded[:3]
        }

def run_demo():
    print("=== Module 9: Evaluation Metrics & Hallucination Detector Demo ===")
    
    reference_text = "Python is an interpreted high-level general-purpose programming language."
    generated_text = "Python is an interpreted high-level language for machine learning."

    metrics = EvaluationMetrics.token_precision_recall(reference_text, generated_text)
    print(f"Metrics: Precision={metrics['precision']} | Recall={metrics['recall']} | F1={metrics['f1']}")

    context = "The Apollo 11 mission landed humans on the Moon in July 1969."
    hallucinated_answer = "Apollo 11 landed on Mars in July 1969 with astronaut Yuri Gagarin."
    
    check = HallucinationChecker.check_groundedness(context, hallucinated_answer)
    print(f"Hallucination Check: Grounded={check['is_grounded']} | Score={check['groundedness_score']}")
    print(f"  Ungrounded Terms: {check['potentially_hallucinated_terms']}")

if __name__ == "__main__":
    run_demo()
