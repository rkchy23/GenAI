"""
01_chat_completion_memory_types.py
-----------------------------------
Demonstrates:
1. ConversationBufferMemory (Full conversation history).
2. ConversationWindowMemory (Sliding window of last K turns).
3. ConversationSummaryMemory (LLM-summarized memory over time).
"""

from typing import List, Dict

class ConversationMemoryManager:
    def __init__(self, window_k: int = 2):
        self.buffer: List[Dict[str, str]] = []
        self.window_k = window_k
        self.summary = ""

    def add_turn(self, role: str, content: str):
        self.buffer.append({"role": role, "content": content})

    def get_buffer_memory(self) -> List[Dict[str, str]]:
        return self.buffer

    def get_window_memory(self) -> List[Dict[str, str]]:
        return self.buffer[-(self.window_k * 2):]

    def update_summary_memory(self) -> str:
        topics = [m['content'] for m in self.buffer if m['role'] == 'user']
        self.summary = f"User discussed: {', '.join(topics[:3])}"
        return self.summary

def run_demo():
    print("=== Module 7: Conversational Memory Types Demo ===")
    mem = ConversationMemoryManager(window_k=2)

    turns = [
        ("user", "Hi, my name is Rajesh."),
        ("assistant", "Hello Rajesh! How can I assist you today?"),
        ("user", "I am studying GenAI and Prompt Engineering."),
        ("assistant", "That is great! GenAI covers LLMs, RAG, and Agents."),
        ("user", "What topic am I studying?"),
    ]

    for role, text in turns:
        mem.add_turn(role, text)

    print("--- 1. Full Buffer Memory ---")
    print(f"Total turns stored: {len(mem.get_buffer_memory())}")

    print("\n--- 2. Sliding Window Memory (Last 2 turns) ---")
    for msg in mem.get_window_memory():
        print(f"  {msg['role'].upper()}: {msg['content']}")

    print("\n--- 3. Summary Memory ---")
    print(f"  Summary: {mem.update_summary_memory()}")

if __name__ == "__main__":
    run_demo()
