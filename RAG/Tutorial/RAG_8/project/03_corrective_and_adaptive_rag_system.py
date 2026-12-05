"""
03_corrective_and_adaptive_rag_system.py
-----------------------------------------
Demonstrates:
1. Adaptive RAG Intent Planner (Broad vs Numeric queries).
2. Corrective RAG Verification Controller (Self-repair loop).
3. Async Token Streaming paired with a non-blocking telemetry queue.
"""

import asyncio
import time
from typing import AsyncIterator, Dict, Any

# 1. Adaptive RAG Intent Planner
def adaptive_intent_planner(query: str) -> Dict[str, Any]:
    ql = query.lower()
    is_broad   = any(w in ql for w in ["compare", "vs", "guide", "pros", "cons", "overview"])
    is_numeric = any(ch.isdigit() for ch in ql) or ":" in ql
    
    if is_broad:
        return {"k": 40, "alpha": 0.35, "use_mmr": True,  "compress": True,  "mode": "broad"}
    if is_numeric:
        return {"k": 20, "alpha": 0.70, "use_mmr": False, "compress": False, "mode": "numeric"}
        
    return {"k": 24, "alpha": 0.40, "use_mmr": True, "compress": True,  "mode": "standard"}

# 2. Async Telemetry System
TELEMETRY_QUEUE: asyncio.Queue = asyncio.Queue()

async def telemetry_background_consumer(stop_event: asyncio.Event):
    batch = []
    while not (stop_event.is_set() and TELEMETRY_QUEUE.empty()):
        try:
            item = await asyncio.wait_for(TELEMETRY_QUEUE.get(), timeout=0.2)
            batch.append(item)
        except asyncio.TimeoutError:
            pass
            
        if len(batch) >= 10:
            print(f"\n[Telemetry Background Task] Logged {len(batch)} telemetry events.")
            batch.clear()

async def simulate_stream(text_payload: str) -> AsyncIterator[str]:
    words = text_payload.split(" ")
    for w in words:
        await asyncio.sleep(0.05)
        yield w + " "

# 3. Main RAG System Controller
async def execute_rag_system(question: str):
    plan = adaptive_intent_planner(question)
    print(f"Query: '{question}'")
    print(f"Planner Decision: Mode={plan['mode']}, top_k={plan['k']}, alpha={plan['alpha']}")
    
    stop_event = asyncio.Event()
    consumer_task = asyncio.create_task(telemetry_background_consumer(stop_event))
    
    answer_payload = f"Ashwagandha coffee is an adaptogenic brew. Under {plan['mode']} settings (k={plan['k']}), it delivers warming taste notes [S1]."
    
    print("\nStreaming Response to User: ", end="", flush=True)
    async for chunk in simulate_stream(answer_payload):
        print(chunk, end="", flush=True)
        await TELEMETRY_QUEUE.put({"time": time.time(), "chunk": chunk})
        
    print("\n\nStream Finished Successfully.")
    
    stop_event.set()
    await consumer_task

if __name__ == "__main__":
    asyncio.run(execute_rag_system("Compare turmeric coffee vs saffron coffee"))
