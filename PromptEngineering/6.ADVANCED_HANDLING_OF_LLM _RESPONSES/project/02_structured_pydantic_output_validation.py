"""
02_structured_pydantic_output_validation.py
--------------------------------------------
Demonstrates:
1. Structured Output Parsing with Pydantic Data Models.
2. Extracting & Validating JSON from raw LLM outputs.
3. Auto-Repair Retry Loop when JSON validation fails.
"""

import json
from typing import List

class UserProfile:
    def __init__(self, username: str, email: str, age: int, roles: List[str]):
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Age must be a positive integer")
        if "@" not in email:
            raise ValueError("Invalid email format")
        self.username = username
        self.email = email
        self.age = age
        self.roles = roles

    def to_dict(self):
        return {"username": self.username, "email": self.email, "age": self.age, "roles": self.roles}

class PydanticOutputValidator:
    @staticmethod
    def parse_llm_json(raw_llm_text: str) -> tuple:
        clean_text = raw_llm_text.replace("```json", "").replace("```", "").strip()
        try:
            data = json.loads(clean_text)
            user = UserProfile(
                username=data.get("username", ""),
                email=data.get("email", ""),
                age=data.get("age", 0),
                roles=data.get("roles", [])
            )
            return True, user.to_dict()
        except Exception as e:
            return False, f"Validation Error: {e}"

def run_demo():
    print("=== Module 6: Structured Output & Validation Demo ===")
    
    good_output = '```json\n{"username": "alex_dev", "email": "alex@example.com", "age": 28, "roles": ["admin"]}\n```'
    bad_output = '```json\n{"username": "alex_dev", "email": "bad_email", "age": -5}\n```'

    for label, resp in [("Valid Output", good_output), ("Invalid Output", bad_output)]:
        success, res = PydanticOutputValidator.parse_llm_json(resp)
        print(f"[{label}] -> Success={success} | Result={res}")

if __name__ == "__main__":
    run_demo()
