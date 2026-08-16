# Module 5: Error Handling & Fallbacks for Async Multi-Tool Orchestration

## Objective
By the end of this module, you will be able to:
- Identify key points of failure in multi-tool asynchronous systems.
- Apply six core error-handling design principles: Failure Isolation, Timeout Enforcement, Fallbacks, Schema Validation, Aggregation, and Structured Error Surfacing.
- Use libraries (like **Pydantic**) to validate API payloads.
- Design prompts that allow the LLM to explain tool failures conversationally.

---

## The Risk of Multi-Tool Failures

In a single function setup, if an API fails, the entire application request errors out. In a multi-tool setup (e.g., Weather + Hotels + Currency), a single API failure should not crash the system.

If the Hotel API times out while the Weather and Currency APIs succeed, the system should process the partial success rather than returning a generic *"Something went wrong"* error.

---

## Six Core Principles for Resilient Tool Integration

### 1. Isolate Failures (Graceful Degradation)
Wrap each independent async tool task in a separate `try/except` block. A failure in one tool must not propagate to other running tasks.
- **Bad Design:** If any API fails, the entire workflow crashes.
- **Good Design:** If the Hotel API fails, return the weather and currency data, with a note that hotel data is temporarily unavailable.

```json
{
  "weather": { "temperature": "28°C", "condition": "Sunny" },
  "hotels": { "error": "Hotel search service timed out" },
  "currency": { "USD_to_INR": "83.20" }
}
```

### 2. Use Timeouts Aggressively
External APIs can hang or slow down under load. Set a maximum timeout limit (e.g., $5.0\text{ s}$) for each API call. If the API does not respond within this window, abort the request and proceed.

```python
import asyncio

# Implementing timeouts in async network calls
try:
    async with asyncio.timeout(5.0):
        hotels = await fetch_hotels_api(city)
except TimeoutError:
    hotels = {"error": "Request timed out after 5.0 seconds"}
```

### 3. Provide Fallback Data
When real-time data is unavailable, use cached values, fallback providers, or default placeholders to preserve usability.
- **Caching:** If the currency conversion API fails, use the cached exchange rate from the previous hour.
- **Static Defaults:** If weather forecast fails, return a warning: *"Weather forecast service currently offline."*

### 4. Enforce Schema Validation (Pydantic)
Never assume external APIs will return valid payloads. Validate incoming data before sending it to the model.

```python
from pydantic import BaseModel, ValidationError

class WeatherResponseSchema(BaseModel):
    temperature: str
    condition: str
    humidity: str

try:
    # Validate raw JSON API response against the expected schema
    validated_data = WeatherResponseSchema(**api_response)
except ValidationError as e:
    # Fail fast and fallback
    validated_data = {"error": "API returned corrupted schema", "details": e.errors()}
```

### 5. Aggregate Results
Collect both successes and errors into a single, unified JSON payload. This gives the LLM a complete overview of the current session state.

```json
{
  "weather": { "temperature": "28°C", "condition": "Sunny" },
  "hotels": { "error": "Timeout" },
  "currency": { "USD_to_INR": "83.20" }
}
```

### 6. Surface Structured Errors to the LLM
Do not hide API failures from the LLM. If a tool fails, supply the error message directly in the tool response. The model can then explain the failure to the user in a helpful, conversational tone.
- **Structured Tool Response:** `{"hotels": {"error": "Service temporarily unavailable"}}`
- **LLM Output to User:** *"I was able to check the weather and currency rates for Bali, but the hotel booking system is currently down. Would you like me to try again in a few minutes?"*

---

## Session 8 Summary & Key Takeaways

1. **Function Calling Bridges LLM Limitations:** It allows next-token predictors to bypass their knowledge cutoff, query live databases, perform precise mathematical calculations, and trigger real-world actions.
2. **Tool Definitions Shape Actions:** A Tool Card acts as the API specification for the model, detailing the Name, Description, and JSON Parameters Schema required to build requests.
3. **The Lifecycle Loop:** User Query ➔ Model matches intent and outputs JSON ➔ Developer backend runs Python code ➔ Output is sent back to LLM ➔ LLM translates JSON into a conversational response.
4. **Orchestrating Multiple Tools:** Tasks can be orchestrated **sequentially** (where one tool's output is fed into another's input) or **asynchronously** in parallel (Fan-Out/Fan-In to minimize latency).
5. **Engineering for Resilience:** Production-ready systems require strict schema validation (using libraries like Pydantic), per-request timeouts (e.g., $5.0\text{ s}$), isolated `try/except` blocks, and structured error reporting.
