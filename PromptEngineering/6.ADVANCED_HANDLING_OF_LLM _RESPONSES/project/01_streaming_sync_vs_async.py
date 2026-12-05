"""
01_streaming_sync_vs_async.py
-----------------------------
Demonstrates:
1. Synchronous Token Streaming Generator.
2. Asynchronous Token Streaming (`async for`).
3. Low-Latency Time-To-First-Token (TTFT) optimization.
"""

import time
import asyncio
from typing import Generator, AsyncGenerator

def sync_token_stream(prompt: str) -> Generator[str, None, None]:
    tokens = ["Deep", " Learning", " models", " stream", " output", " token", " by", " token."]
    for tok in tokens:
        time.sleep(0.02)
        yield tok

async def async_token_stream(prompt: str) -> AsyncGenerator[str, None]:
    tokens = ["LangChain", " enables", " asynchronous", " response", " streaming", " smoothly."]
    for tok in tokens:
        await asyncio.sleep(0.02)
        yield tok

async def main():
    print("=== Module 6: Streaming Output (Sync vs Async) Demo ===")
    
    print("--- 1. Synchronous Streaming ---")
    start = time.time()
    for chunk in sync_token_stream("Hello"):
        print(chunk, end="", flush=True)
    print(f" [Sync: {time.time() - start:.3f}s]")

    print("\n--- 2. Asynchronous Streaming ---")
    start = time.time()
    async for chunk in async_token_stream("Hello"):
        print(chunk, end="", flush=True)
    print(f" [Async: {time.time() - start:.3f}s]")

if __name__ == "__main__":
    asyncio.run(main())
