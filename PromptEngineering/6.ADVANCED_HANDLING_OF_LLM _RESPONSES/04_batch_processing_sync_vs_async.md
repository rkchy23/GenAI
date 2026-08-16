# Module 4: Batch Processing (Sync vs. Async)

### Objective
By the end of this module, you will be able to:
- Understand the benefits of batching inputs in production systems.
- Explain the difference between `.batch()` and `.abatch()` in LangChain.
- Implement batch processing code to query the model with multiple inputs concurrently.

---

### What is Batch Processing?

Suppose you need to summarize 100 resumes, analyze 1,000 customer reviews, or generate 500 product descriptions. 

If you send these inputs to the LLM one by one in a manual loop, your application will:
- Process tasks sequentially, making it incredibly slow.
- Open and close HTTP connections repeatedly.
- Block threads, risking network timeouts.

**Batch Processing** is the practice of bundling multiple prompts or inputs together and sending them to the model concurrently so they can be processed efficiently in parallel.

---

### Why is Batch Processing Useful?

1.  **Performance (Speed):** 
    Instead of waiting for 100 sequential requests to resolve (which could take several minutes), batching fires requests concurrently. The total execution time shrinks closer to the duration of the single slowest request in the batch.
2.  **Scalability:**
    When deploying automated background tasks (such as nightly data pipelines or grading student essays), batching provides a structured queue mechanism to process large datasets without overloading the main thread.
3.  **Cleaner Code:**
    Instead of writing multi-threaded pools or complex error-prone loops in raw Python, LangChain allows you to handle batching in a single method call.

---

### LangChain Batch Methods

Every LangChain Runnable implements two batching methods:

#### 1. Synchronous Batching: `.batch()`
The `.batch()` method takes a list of inputs, processes them concurrently (by default, using an internal thread pool), and blocks execution until all responses are received.

```python
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

prompts = [
    "What is the capital of France?",
    "What is the capital of Japan?",
    "What is the capital of India?",
]

# Run concurrent batch request (blocking till all complete)
responses = llm.batch(prompts)

for p, r in zip(prompts, responses):
    print(f"Prompt: {p} -> Response: {r.content.strip()}")
```

---

#### 2. Asynchronous Batching: `.abatch()`
In high-concurrency applications (like web backends, customer service portals, or dashboards), synchronous batching acts as a bottleneck. `.abatch()` processes multiple prompts asynchronously, yielding control back to the event loop so the program can execute other tasks concurrently.

```python
import asyncio
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

async def main():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )
    
    resumes = [
        "Resume details of Priya: 4 years data science experience, python expert.",
        "Resume details of Aman: 2 years java developer, spring boot expert.",
        "Resume details of Sam: 8 years project manager, certified scrum master."
    ]
    
    prompts = [
        f"Extract key skills and experience from: {resume}" for resume in resumes
    ]
    
    print("Sending async batch request...")
    # Trigger non-blocking batch execution
    responses = await llm.abatch(prompts)
    
    for r in responses:
        print(f"Summary:\n{r.content.strip()}\n" + "-"*30)

asyncio.run(main())
```

---

### Comparison of Batch Methods

| Method | Behavior | Blocking? | Best For |
| :--- | :--- | :--- | :--- |
| **`.batch()`** | Runs inputs concurrently using internal multi-threading. | **Yes** (blocks execution until the entire batch finishes). | Offline scripts, data pipelines, small-to-medium datasets. |
| **`.abatch()`** | Runs inputs asynchronously using Python's event loop. | **No** (non-blocking; releases execution control). | High-concurrency web apps, FastAPI endpoints, multi-user platforms. |
