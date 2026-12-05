"""
01_llm_training_pipeline_simulation.py
--------------------------------------
Demonstrates:
1. The 3-Stage LLM Training Pipeline (Pre-training -> SFT -> RLHF / DPO).
2. Reward Modeling & Preference Pair Scoring.
3. Model Alignment & Instruction Following.
"""

from typing import Dict, List

class LLMTrainingPipelineSimulator:
    def __init__(self):
        self.stage = "Uninitialized"

    def stage_1_pretraining(self, raw_corpus_tokens: int):
        print(f"[Stage 1: Pre-training] Self-supervised training on {raw_corpus_tokens:,} tokens...")
        self.stage = "Base Model (Pre-trained)"

    def stage_2_sft(self, instruction_dataset_size: int):
        print(f"[Stage 2: SFT] Fine-tuning on {instruction_dataset_size:,} Q&A instruction pairs...")
        self.stage = "SFT Model (Instruct Tuned)"

    def stage_3_rlhf(self, preference_pairs: List[Dict[str, str]]):
        print(f"[Stage 3: RLHF / DPO] Reward Model Alignment on {len(preference_pairs)} preference pairs:")
        for pair in preference_pairs:
            print(f"  Prompt: '{pair['prompt']}'")
            print(f"   Chosen (+):  {pair['chosen']}")
            print(f"   Rejected (-): {pair['rejected']}")
        self.stage = "Aligned Production LLM (RLHF-tuned)"

def run_demo():
    print("=== Module 2: LLM Training Pipeline Simulation ===")
    sim = LLMTrainingPipelineSimulator()
    sim.stage_1_pretraining(raw_corpus_tokens=2_000_000_000)
    sim.stage_2_sft(instruction_dataset_size=50_000)
    
    prefs = [
        {"prompt": "How to make tea?", "chosen": "Step-by-step guide with safety tips.", "rejected": "Tea is good."},
        {"prompt": "Write Python code for sort", "chosen": "Clean sorted() example with docstring.", "rejected": "Use python."}
    ]
    sim.stage_3_rlhf(prefs)
    print(f"Final Model Alignment State: {sim.stage}")

if __name__ == "__main__":
    run_demo()
