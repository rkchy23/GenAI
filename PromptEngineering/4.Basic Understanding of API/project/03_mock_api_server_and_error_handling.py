"""
03_mock_api_server_and_error_handling.py
-----------------------------------------
Demonstrates:
1. Serverful vs Serverless API lifecycle.
2. Rate Limiting (429 Too Many Requests) & Authentication checking (401 Unauthorized).
3. Status Codes: 200 OK, 400 Bad Request, 401 Unauthorized, 429 Rate Limit.
"""

from typing import Dict, Any

class MockAPIServer:
    def __init__(self):
        self.rate_limit_max = 3
        self.request_count = 0

    def handle_request(self, auth_token: str, payload: Dict[str, Any]) -> tuple:
        if auth_token != "Bearer valid_key":
            return 401, {"error": "Unauthorized: Invalid API Key"}

        self.request_count += 1
        if self.request_count > self.rate_limit_max:
            return 429, {"error": "Rate Limit Exceeded. Try again in 60s."}

        if "prompt" not in payload:
            return 400, {"error": "Bad Request: Missing 'prompt' field"}

        return 200, {"status": "success", "result": f"Processed: '{payload['prompt']}'"}

def run_demo():
    print("=== Module 4: Server API Lifecycle & Error Codes Demo ===")
    server = MockAPIServer()

    requests_to_test = [
        ("Invalid Auth", "Bearer bad_token", {"prompt": "Test"}),
        ("Bad Payload", "Bearer valid_key", {}),
        ("Valid Req 1", "Bearer valid_key", {"prompt": "Query 1"}),
        ("Valid Req 2", "Bearer valid_key", {"prompt": "Query 2"}),
        ("Valid Req 3", "Bearer valid_key", {"prompt": "Query 3"}),
        ("Rate Limited Req", "Bearer valid_key", {"prompt": "Query 4"}),
    ]

    for label, token, body in requests_to_test:
        code, resp = server.handle_request(token, body)
        print(f"[{label:<16}] Status: {code} | Body: {resp}")

if __name__ == "__main__":
    run_demo()
