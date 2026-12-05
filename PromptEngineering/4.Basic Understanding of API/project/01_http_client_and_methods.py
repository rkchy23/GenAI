"""
01_http_client_and_methods.py
-----------------------------
Demonstrates:
1. HTTP Protocol & Methods (GET, POST, PUT, DELETE).
2. Headers, Query Parameters, and Status Code Handling.
3. Client-Server Communication Cycle.
"""

import json
from typing import Dict, Any

class MockHTTPClient:
    def __init__(self, base_url: str = "https://api.genai.example.com"):
        self.base_url = base_url
        self.headers = {"Authorization": "Bearer mock_sk_123456", "Content-Type": "application/json"}

    def request(self, method: str, endpoint: str, payload: Dict[str, Any] = None) -> Dict[str, Any]:
        full_url = f"{self.base_url}{endpoint}"
        print(f"[HTTP Request] {method} {full_url}")
        if payload:
            print(f"  Payload: {json.dumps(payload)}")

        if method == "GET":
            return {"status": 200, "data": {"message": "Success", "items": ["model_v1", "model_v2"]}}
        elif method == "POST":
            return {"status": 201, "data": {"id": "req_8899", "created": True, "output": "LLM output generated"}}
        elif method == "DELETE":
            return {"status": 204, "data": {"message": "Resource deleted"}}
        else:
            return {"status": 405, "error": "Method Not Allowed"}

def run_demo():
    print("=== Module 4: HTTP Methods & API Client Demo ===")
    client = MockHTTPClient()
    
    res_get = client.request("GET", "/v1/models")
    print(f"Response ({res_get['status']}): {res_get['data']}")

    res_post = client.request("POST", "/v1/chat/completions", payload={"prompt": "Hello AI", "max_tokens": 50})
    print(f"Response ({res_post['status']}): {res_post['data']}")

if __name__ == "__main__":
    run_demo()
