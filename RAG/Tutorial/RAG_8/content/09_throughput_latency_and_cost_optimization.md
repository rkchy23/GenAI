# Module 9: Throughput, Latency & Cost Optimization

In this module, we examine optimization techniques to minimize $p95$ latency, control LLM token spend, and implement non-blocking asynchronous telemetry streaming.

---

## 1. Latency & Cost Bottlenecks in RAG

LLM generation tokens account for over **85% of total RAG query latency and cost**. Unoptimized context windows (packing 8,000 raw tokens into prompts) severely inflate API bills and degrade response times.

```mermaid
graph TD
    subgraph Synchronous Blocking Pipeline [Unoptimized Pipeline - High Latency]
        Req1[User Request] --> LLM1[Generate Full Response]
        LLM1 --> Log1[Synchronous Logging & Telemetry DB Insert]
        Log1 --> Eval1[Synchronous RAGAS Evaluation]
        Eval1 --> User1[Deliver Answer to User after 4.5 seconds]
        style Synchronous Blocking Pipeline fill:#fee,stroke:#f88,stroke-width:1px
    end

    subgraph Async Streaming Pipeline [Optimized Pipeline - Low Perceived Latency]
        Req2[User Request] --> Stream[Async Token Streaming]
        Stream -->|Token 1, 2, 3...| User2[User sees immediate response at 0.3 seconds]
        Stream -->|Buffer Tokens| Queue[Async Telemetry Queue]
        Queue -->|Background Task| AsyncSink[Background Logging & RAGAS Eval]
        style Async Streaming Pipeline fill:#efe,stroke:#8f8,stroke-width:1px
    end
```

---

## 2. Comparison: Logging Strategies

| Strategy | Execution Mechanism | Latency Impact | Use Case |
| :--- | :--- | :--- | :--- |
| **Inline Per-Token Logging** | DB insert triggered on every single token stream tick. | **Severe Bottleneck**: Stutters output and increases I/O overhead. | Not recommended for production. |
| **Synchronous Full-Text Logging** | Blocks user response until full answer is written to database. | **High Latency**: Delivers response only after telemetry completes. | Acceptable for batch background jobs. |
| **Async Batched Logging** | Streams tokens immediately to UI while buffering telemetry into an `asyncio.Queue`. | **Optimal**: Zero user latency impact with complete logging auditability. | **Gold Standard for Production**. |

---

## 3. Cost Control Techniques

1. **Context Budgeting**: Cap prompt context windows to $\le 1,200$ tokens using extractive compression and deduplication.
2. **Model Tier Routing**: Use fast, inexpensive models (e.g., `gemini-1.5-flash`) for side-tasks like query transformation, RAGAS evaluations, and routing, reserving heavy models (`gemini-1.5-pro` / `gpt-4o`) exclusively for synthesis.
3. **Multi-Tier Caching**:
   * **Retrieval Cache**: Maps `(tenant_id, normalized_query)` $\rightarrow$ candidate doc IDs.
   * **Prompt Cache**: Maps `hash(prompt)` $\rightarrow$ pre-generated answer.

---

## 4. Python Implementation: Async Token Streaming with Background Telemetry

The following script demonstrates streaming tokens directly to the user while enqueuing telemetry and evaluation tasks into a non-blocking background queue:

```python
import asyncio
import time
import json
from typing import AsyncIterator, Dict, Any

# 1. Asynchronous Telemetry Queue & Background Consumer
TELEMETRY_QUEUE: asyncio.Queue[Dict[str, Any]] = asyncio.Queue()

async def background_telemetry_consumer(stop_event: asyncio.Event):
    batch = []
    last_flush = time.time()
    
    while not (stop_event.is_set() and TELEMETRY_QUEUE.empty()):
        try:
            item = await asyncio.wait_for(TELEMETRY_QUEUE.get(), timeout=0.2)
            batch.append(item)
        except asyncio.TimeoutError:
            pass
            
        # Flush batch every 32 items or 1.5 seconds
        if len(batch) >= 32 or (batch and time.time() - last_flush > 1.5):
            print(f"[Telemetry Sink] Flushed batch of {len(batch)} records.")
            batch.clear()
            last_flush = time.time()

# 2. Simulated Async LLM Stream
async def simulate_llm_stream(prompt: str) -> AsyncIterator[str]:
    tokens = ["Turmeric ", "coffee ", "blends ", "espresso ", "with ", "turmeric ", "and ", "black ", "pepper."]
    for t in tokens:
        await asyncio.sleep(0.08)  # Simulate token generation tick
        yield t

# 3. Main Stream Controller
async def stream_answer_with_telemetry(question: str, context: str):
    stop_event = asyncio.Event()
    consumer_task = asyncio.create_task(background_telemetry_consumer(stop_event))
    
    token_buffer = []
    print("User Stream: ", end="", flush=True)
    
    # Stream tokens directly to UI without blocking
    async for token in simulate_llm_stream(f"Q: {question}\nCTX: {context}"):
        print(token, end="", flush=True)
        token_buffer.append(token)
        
        # Non-blocking telemetry enqueue
        await TELEMETRY_QUEUE.put({"time": time.time(), "event": "token_tick", "token": token})
        
    print("\n[Stream Complete]")
    
    # Enqueue final evaluation task
    full_answer = "".join(token_buffer)
    await TELEMETRY_QUEUE.put({"time": time.time(), "event": "eval_request", "question": question, "answer": full_answer})
    
    # Signal background consumer to drain and finish
    stop_event.set()
    await consumer_task

# Run event loop
asyncio.run(stream_answer_with_telemetry("What is turmeric coffee?", "Turmeric coffee blends espresso with spices."))
```
