"""
03_guardrails_and_batch_processing.py
--------------------------------------
Demonstrates:
1. AI Guardrails (Regex PII Redaction & Safety Checks).
2. Batch Processing for High-Throughput Request Queues.
3. Synchronous vs Asynchronous Batching Comparison.
"""

import re
import asyncio
from typing import List, Dict, Any

class GuardrailScanner:
    EMAIL_REGEX = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    PHONE_REGEX = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'

    @classmethod
    def redact_pii(cls, text: str) -> str:
        sanitized = re.sub(cls.EMAIL_REGEX, "[REDACTED_EMAIL]", text)
        sanitized = re.sub(cls.PHONE_REGEX, "[REDACTED_PHONE]", sanitized)
        return sanitized

async def process_batch_item(item_id: int, text: str) -> Dict[str, Any]:
    await asyncio.sleep(0.01)
    clean_text = GuardrailScanner.redact_pii(text)
    return {"id": item_id, "original": text, "clean": clean_text}

async def run_batch_pipeline(items: List[str]):
    print(f"=== Processing Batch of {len(items)} Items with Guardrails ===")
    tasks = [process_batch_item(i, text) for i, text in enumerate(items, 1)]
    results = await asyncio.gather(*tasks)
    for r in results:
        print(f"  Item {r['id']}: Original='{r['original']}' -> Clean='{r['clean']}'")

def run_demo():
    print("=== Module 6: Guardrails & Batch Processing Demo ===")
    sample_batch = [
        "Contact me at john.doe@email.com for details.",
        "Customer phone number is 555-123-4567.",
        "Standard query with no PII information included."
    ]
    asyncio.run(run_batch_pipeline(sample_batch))

if __name__ == "__main__":
    run_demo()
