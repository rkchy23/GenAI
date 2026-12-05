"""
01_llm_api_authentication_and_client.py
----------------------------------------
Demonstrates:
1. Secure API Key handling via Environment Variables (`os.getenv`).
2. Black-box LLM API Client wrapper.
3. Cost & Token Usage Tracking.
"""

import os
from typing import Dict, Any

class SecureLLMClient:
    def __init__(self, api_key: str = None, model: str = "gpt-4o"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "sk-simulated-key-998877")
        self.model = model
        self.total_tokens_used = 0

    def generate(self, prompt: str, max_tokens: int = 100) -> Dict[str, Any]:
        print(f"[LLM Client] Request to {self.model} (Key: {self.api_key[:6]}...)")
        
        prompt_tokens = len(prompt.split()) * 2
        completion_tokens = min(max_tokens, 20)
        total_tokens = prompt_tokens + completion_tokens
        self.total_tokens_used += total_tokens

        return {
            "model": self.model,
            "choices": [{"message": {"role": "assistant", "content": f"Response to: '{prompt}'"}}],
            "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens, "total_tokens": total_tokens}
        }

def run_demo():
    print("=== Module 5: LLM API Client & Auth Demo ===")
    client = SecureLLMClient(model="claude-3.5-sonnet")
    resp = client.generate("Explain black-box LLM APIs in simple terms.")
    
    print(f"Response: {resp['choices'][0]['message']['content']}")
    print(f"Token Usage: {resp['usage']}")
    print(f"Cumulative Tokens: {client.total_tokens_used}")

if __name__ == "__main__":
    run_demo()
