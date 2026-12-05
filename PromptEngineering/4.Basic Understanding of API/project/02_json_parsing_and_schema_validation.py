"""
02_json_parsing_and_schema_validation.py
-----------------------------------------
Demonstrates:
1. JSON Serialization & Deserialization.
2. Robust Error Handling for Malformed JSON.
3. Schema key validation for API payloads.
"""

import json
from typing import Dict, Any

class JSONPayloadHandler:
    REQUIRED_KEYS = ["model", "messages", "temperature"]

    @classmethod
    def parse_and_validate(cls, raw_json_str: str) -> Dict[str, Any]:
        try:
            data = json.loads(raw_json_str)
        except json.JSONDecodeError as e:
            return {"valid": False, "error": f"JSON Syntax Error: {e}"}

        missing = [k for k in cls.REQUIRED_KEYS if k not in data]
        if missing:
            return {"valid": False, "error": f"Missing required keys: {missing}"}

        return {"valid": True, "data": data}

def run_demo():
    print("=== Module 4: JSON Parsing & Validation Demo ===")
    
    valid_json = '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hi"}], "temperature": 0.7}'
    malformed_json = '{"model": "gpt-4o", "messages": bad_json}'
    incomplete_json = '{"model": "gpt-4o"}'

    for label, raw in [("Valid Payload", valid_json), ("Malformed Syntax", malformed_json), ("Missing Keys", incomplete_json)]:
        res = JSONPayloadHandler.parse_and_validate(raw)
        print(f"[{label}] -> Valid={res['valid']} | Details={res.get('data') or res.get('error')}")

if __name__ == "__main__":
    run_demo()
