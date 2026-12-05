"""
01_short_vs_long_term_memory_simulation.py

Demonstrates the functional difference between:
1. Short-Term Working Memory (Context Window with sliding buffer and overflow eviction)
2. Long-Term Memory (Persistent vector store retrieving facts across long dialogue sessions)
"""

import math
from typing import List, Dict, Any, Optional


# =====================================================================
# 1. Short-Term Memory: Sliding Context Window Buffer
# =====================================================================

class ShortTermMemoryBuffer:
    """
    Simulates an LLM Context Window with a fixed maximum token/turn capacity.
    Exceeding the buffer triggers Overflow Forgetting (FIFO eviction).
    """
    def __init__(self, max_turns: int = 3):
        self.max_turns = max_turns
        self.buffer: List[Dict[str, str]] = []

    def add_turn(self, role: str, message: str):
        if len(self.buffer) >= self.max_turns:
            evicted = self.buffer.pop(0)
            print(f"  [SHORT-TERM OVERFLOW] Evicted oldest turn: {evicted['role']}: '{evicted['message']}'")
        self.buffer.append({"role": role, "message": message})

    def get_context(self) -> List[Dict[str, str]]:
        return list(self.buffer)


# =====================================================================
# 2. Long-Term Memory: Vector Store Simulator
# =====================================================================

class LongTermVectorStore:
    """
    Simulates a persistent Vector Store.
    Uses mock dense embeddings and Cosine Similarity math for retrieval across sessions.
    """
    def __init__(self):
        self.store: List[Dict[str, Any]] = []

    @staticmethod
    def _mock_embedding(text: str) -> List[float]:
        # Generate a 3-dim mock vector based on keyword frequencies
        text_lower = text.lower()
        v1 = 1.0 if any(k in text_lower for k in ["diet", "vegetarian", "food", "paneer"]) else 0.1
        v2 = 1.0 if any(k in text_lower for k in ["hotel", "hilton", "stay", "room"]) else 0.1
        v3 = 1.0 if any(k in text_lower for k in ["flight", "aisle", "seat", "london"]) else 0.1
        
        norm = math.sqrt(v1*v1 + v2*v2 + v3*v3)
        return [v1/norm, v2/norm, v3/norm]

    @staticmethod
    def cosine_similarity(vA: List[float], vB: List[float]) -> float:
        dot = sum(a * b for a, b in zip(vA, vB))
        return round(dot, 4)

    def add_memory(self, memory_id: str, text: str, tag: str):
        vec = self._mock_embedding(text)
        self.store.append({"id": memory_id, "text": text, "tag": tag, "vector": vec})
        print(f"  [LONG-TERM STORED] ID: '{memory_id}' | Text: '{text}'")

    def search(self, query: str, top_k: int = 1) -> Optional[Dict[str, Any]]:
        query_vec = self._mock_embedding(query)
        best_item = None
        max_sim = -1.0

        for item in self.store:
            sim = self.cosine_similarity(query_vec, item["vector"])
            if sim > max_sim:
                max_sim = sim
                best_item = item

        if best_item and max_sim > 0.5:
            return {"memory": best_item, "similarity": max_sim}
        return None


# =====================================================================
# 3. HealthMate Agent Memory Simulation
# =====================================================================

def run_memory_simulation():
    print("=" * 65)
    print("DEMO: Short-Term vs Long-Term Memory Simulation (HealthMate Agent)")
    print("=" * 65)
    
    stm = ShortTermMemoryBuffer(max_turns=3)
    ltm = LongTermVectorStore()

    # Step 1: Ingest Long-Term User Fact
    print("\n--- Session 1: User specifies health preferences ---")
    ltm.add_memory("mem_101", "User is strict vegetarian and manages diabetes", "diet_health")
    ltm.add_memory("mem_102", "User prefers evening workout reminders", "schedule")

    # Step 2: Multi-turn dialogue in Short-Term Buffer
    print("\n--- Session 2: Long multi-turn chat causing Context Overflow ---")
    stm.add_turn("User", "Turn 1: Recommend a high protein dinner.")
    stm.add_turn("User", "Turn 2: What is the weather today in Delhi?")
    stm.add_turn("User", "Turn 3: Remind me to call Mom at 8 PM.")
    
    # Adding Turn 4 triggers eviction of Turn 1 in short-term buffer
    stm.add_turn("User", "Turn 4: What dinner did I originally ask for in Turn 1?")

    print("\nShort-Term Buffer Current Contents:")
    for t in stm.get_context():
        print(f"  - {t['role']}: '{t['message']}'")

    # Step 3: Long-Term Memory Rescue
    print("\n--- Rescuing Context via Long-Term Vector Retrieval ---")
    query = "vegetarian diabetic dinner options"
    res = ltm.search(query)
    
    if res:
        print(f"Retrieved Memory: '{res['memory']['text']}' (Similarity Score: {res['similarity']})")
        print("AGENT RESPONSE: 'Since you are a strict vegetarian managing diabetes, I recommend a High-Protein Paneer & Tofu Bowl under 400 calories!'")
    else:
        print("No long-term memory found.")

    print("\n--> Demonstration Complete!\n")


if __name__ == "__main__":
    run_memory_simulation()
