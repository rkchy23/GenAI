"""
03_context_window_and_token_pruning.py
---------------------------------------
Demonstrates:
1. Context Window Token Limit Management.
2. Dynamic Message Pruning & System Prompt Preservation.
3. Context Compression & Token Budget Allocation.
"""

from typing import List, Dict

class ContextWindowManager:
    def __init__(self, max_token_budget: int = 100):
        self.max_token_budget = max_token_budget

    def _estimate_tokens(self, text: str) -> int:
        return len(text.split()) * 2

    def prune_context(self, system_prompt: str, history: List[Dict[str, str]]) -> List[Dict[str, str]]:
        sys_tokens = self._estimate_tokens(system_prompt)
        available_budget = self.max_token_budget - sys_tokens

        pruned = []
        accumulated_tokens = 0

        for msg in reversed(history):
            msg_tokens = self._estimate_tokens(msg["content"])
            if accumulated_tokens + msg_tokens <= available_budget:
                pruned.insert(0, msg)
                accumulated_tokens += msg_tokens
            else:
                break

        final_messages = [{"role": "system", "content": system_prompt}] + pruned
        return final_messages

def run_demo():
    print("=== Module 7: Context Window & Token Pruning Demo ===")
    sys_prompt = "You are a helpful AI assistant specialized in software architecture."
    
    conversation_history = [
        {"role": "user", "content": "What is microservice architecture?"},
        {"role": "assistant", "content": "Microservices decompose apps into small independent services."},
        {"role": "user", "content": "What are the drawbacks of microservices?"},
        {"role": "assistant", "content": "Drawbacks include network latency, logging, and deployment complexity."},
        {"role": "user", "content": "How does Kubernetes help with microservices?"},
    ]

    manager = ContextWindowManager(max_token_budget=50)
    pruned_context = manager.prune_context(sys_prompt, conversation_history)

    print(f"Max Token Budget: 50 tokens")
    print(f"Pruned Context Length: {len(pruned_context)} messages preserved:")
    for m in pruned_context:
        print(f"  [{m['role'].upper()}]: {m['content']}")

if __name__ == "__main__":
    run_demo()
