"""
02_hybrid_retrieval_and_memory_lifecycle.py

Demonstrates the complete Long-Term Memory Lifecycle:
- Memory Generation & Storage
- Hybrid Scoring Engine: Score = 0.6 * Sim + 0.3 * Recency + 0.1 * Importance
- Versioned Updating (v1 -> v2)
- Combined Forgetting Deletion (Stale AND Low Utility)
"""

import time
import math
from typing import List, Dict, Any, Optional


class MemoryRecord:
    def __init__(self, memory_id: str, text: str, user_id: str, importance: float = 0.5, version: int = 1):
        self.memory_id = memory_id
        self.text = text
        self.user_id = user_id
        self.importance = importance  # 0.0 to 1.0 (e.g., allergies = 1.0)
        self.version = version
        self.created_at = time.time()
        self.last_accessed_at = time.time()
        self.access_count = 0
        self.utility_scores: List[float] = []
        self.is_superseded = False
        self.is_deleted = False

    @property
    def average_utility(self) -> float:
        if not self.utility_scores:
            return 1.0  # Optimistic default
        return sum(self.utility_scores) / len(self.utility_scores)


class MemoryLifecycleEngine:
    def __init__(self):
        self.records: Dict[str, MemoryRecord] = {}

    def generate_and_store(self, memory_id: str, text: str, user_id: str, importance: float = 0.5) -> MemoryRecord:
        record = MemoryRecord(memory_id, text, user_id, importance)
        self.records[memory_id] = record
        print(f"  [STORED] ID: {memory_id} (v{record.version}) | Importance: {importance} | Text: '{text}'")
        return record

    def hybrid_retrieve(self, query: str, user_id: str) -> List[Dict[str, Any]]:
        print(f"\n--- Hybrid Retrieval Query: '{query}' (User: {user_id}) ---")
        scored_candidates = []
        current_time = time.time()

        for rec_id, rec in self.records.items():
            if rec.user_id != user_id or rec.is_deleted or rec.is_superseded:
                continue

            # 1. Similarity (Mock calculation)
            sim = 0.9 if any(k in rec.text.lower() for k in query.lower().split()) else 0.2
            
            # 2. Recency Boost (Exponential decay based on elapsed seconds)
            elapsed_sec = current_time - rec.last_accessed_at
            recency = math.exp(-0.05 * elapsed_sec)  # 1.0 when instant, decays over time

            # 3. Hybrid Score Formula: 0.6 * Sim + 0.3 * Recency + 0.1 * Importance
            total_score = round(0.6 * sim + 0.3 * recency + 0.1 * rec.importance, 4)
            
            scored_candidates.append({"record": rec, "score": total_score, "sim": sim, "recency": round(recency, 2)})

        scored_candidates.sort(key=lambda x: x["score"], reverse=True)
        
        for cand in scored_candidates:
            rec = cand["record"]
            rec.access_count += 1
            rec.last_accessed_at = current_time
            print(f"  Candidate '{rec.memory_id}': Score={cand['score']} | Sim={cand['sim']} | Recency={cand['recency']} | Text='{rec.text}'")

        return scored_candidates

    def update_version(self, old_memory_id: str, new_memory_id: str, new_text: str):
        if old_memory_id in self.records:
            old_rec = self.records[old_memory_id]
            old_rec.is_superseded = True
            
            new_rec = MemoryRecord(new_memory_id, new_text, old_rec.user_id, old_rec.importance, version=old_rec.version + 1)
            self.records[new_memory_id] = new_rec
            print(f"  [UPDATED VERSION] '{old_memory_id}' (v{old_rec.version}) superseded by '{new_memory_id}' (v{new_rec.version})")

    def run_combined_forgetting(self, time_stale_seconds: float = 2.0, min_utility_threshold: float = 0.4):
        print("\n--- Running Combined Forgetting Engine (Time Decay AND Low Utility) ---")
        current_time = time.time()
        
        for rec_id, rec in self.records.items():
            if rec.is_deleted:
                continue

            elapsed = current_time - rec.last_accessed_at
            is_stale = elapsed > time_stale_seconds
            is_useless = (rec.access_count >= 2) and (rec.average_utility < min_utility_threshold)

            if is_stale and is_useless:
                rec.is_deleted = True
                print(f"  [FORGOTTEN / DELETED] ID: {rec_id} (Stale: {round(elapsed, 1)}s AND Low Utility: {rec.average_utility})")
            else:
                print(f"  [RETAINED] ID: {rec_id} (Stale={is_stale}, Useless={is_useless})")


def run_demo():
    engine = MemoryLifecycleEngine()

    print("=" * 65)
    print("DEMO: Long-Term Memory Lifecycle Operations")
    print("=" * 65)

    # 1. Generation & Storage
    print("\n1. Memory Generation & Storage Stage:")
    r1 = engine.generate_and_store("mem_1", "Allergic to peanuts and sesame", "user_101", importance=1.0)
    r2 = engine.generate_and_store("mem_2", "Prefers morning coffee", "user_101", importance=0.3)
    r3 = engine.generate_and_store("mem_3", "Small talk: Likes rainy weather", "user_101", importance=0.1)

    # 2. Hybrid Retrieval
    engine.hybrid_retrieve("peanuts allergy food", "user_101")

    # 3. Update Memory Version
    print("\n3. Updating Stage (Append Versioning):")
    time.sleep(1.0)
    engine.update_version("mem_2", "mem_2_v2", "Switched preference to morning tea")

    # Simulate low utility feedback for small talk memory mem_3
    engine.records["mem_3"].utility_scores = [0.1, 0.2]  # Avg utility 0.15
    engine.records["mem_3"].access_count = 3
    time.sleep(2.5)  # Make mem_3 stale (>2.0 seconds)

    # 4. Combined Forgetting Engine
    engine.run_combined_forgetting(time_stale_seconds=2.0, min_utility_threshold=0.4)

    print("\n--> Lifecycle Operations Demo Complete!\n")


if __name__ == "__main__":
    run_demo()
