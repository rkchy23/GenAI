# Module 4: Async Multiple Function Calling (Parallel Workflows)

## Objective
By the end of this module, you will be able to:
- Explain the advantages of **Asynchronous Multiple Function Calling** over synchronous calls.
- Apply the **Fan-Out / Fan-In** software architecture.
- Identify scenarios that benefit from parallel API execution versus those that require sequential pipelines.
- Implement async task gathering using concurrent runtime models (e.g., Python's `asyncio`).

---

## What is Asynchronous Tool Execution?

If a user query requires information from multiple **independent** APIs (where Tool B does not require the output of Tool A), calling them sequentially is highly inefficient.

**Asynchronous Function Calling** kicks off all tool requests concurrently. While one network task is waiting for a remote server response, the backend fires the other API requests, reducing the total wait time to that of the slowest single call. For example, it can reduce latency from $6\text{ s}$ sequentially to only $2\text{ s}$ in parallel.

```plaintext
Synchronous (Sequential):  [Call API 1] ➔ (Wait) ➔ [Call API 2] ➔ (Wait) ➔ [Call API 3] ➔ (Wait) ➔ Total Time: 6s
Asynchronous (Parallel):   [Call API 1] ── (Wait) ──┐
                           [Call API 2] ── (Wait) ──┼──➔ [Gather Results] ➔ Total Time: 2s (Slowest API)
                           [Call API 3] ── (Wait) ──┘
```

---

## The Fan-Out / Fan-In Architecture

Parallel tool execution relies on a two-phase architecture:
- **Fan-Out:** Initiating multiple independent network/API requests simultaneously.
- **Fan-In:** Awaiting the completion of the active tasks and compiling their data payloads into a single structured schema.

---

## Lifecycle: Async Multi-Tool Call Flow

### Step 1: User Sends a Query
- **Query:** *"Plan a trip to Manali for next weekend. Include weather forecast, top hotels, and the currency exchange rate."*

### Step 2: LLM Reasoning & Tool Selection
The LLM recognizes that the query contains three independent sub-tasks. It outputs a list of three distinct function calls in a single JSON array:

```json
[
  {
    "name": "get_weather_info",
    "arguments": { "city": "Manali", "date": "2026-07-25" }
  },
  {
    "name": "get_hotels",
    "arguments": { "city": "Manali", "check_in": "2026-07-25" }
  },
  {
    "name": "get_currency_rate",
    "arguments": { "from_currency": "USD", "to_currency": "INR" }
  }
]
```

### Step 3: Backend Orchestration (Fan-Out Phase)
The developer's backend parses the array and launches all three Python functions concurrently using asynchronous tasks (e.g., `asyncio.create_task()` in Python):

```python
import asyncio

# Fan-out: Kick off all API calls concurrently
task1 = asyncio.create_task(get_weather_info_async(city="Manali"))
task2 = asyncio.create_task(get_hotels_async(city="Manali"))
task3 = asyncio.create_task(get_currency_rate_async(from_curr="USD", to_curr="INR"))
```

### Step 4: Gather Results (Fan-In Phase)
The backend halts execution until the tasks complete, gathering the responses concurrently:

```python
# Fan-in: Wait for all concurrent calls to finish
results = await asyncio.gather(task1, task2, task3)
```

### Step 5: Data Aggregation
The backend merges the successful responses into a unified dictionary structure:

```json
{
  "weather": { "temp": "18°C", "condition": "Cloudy" },
  "hotels": [ { "name": "Hotel Manali Heights" }, { "name": "The Solang Valley Resort" } ],
  "currency_rate": { "USD_to_INR": "83.12" }
}
```

### Step 6: Final Answer Generation
The aggregated payload is returned to the LLM, which compiles the final conversational response:
- **Final Answer:** *"For your trip to Manali, expect cloudy conditions with a high of 18°C. Recommended hotels are Hotel Manali Heights and The Solang Valley Resort. The USD to INR exchange rate is 83.12."*
