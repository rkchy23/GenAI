"""
03_tool_error_handling_and_fallbacks.py
----------------------------------------
Demonstrates:
1. Tool Execution Error Handling & Parameter Validation.
2. Graceful Fallback Strategies when External Tools Fail.
3. Defensive Tool Calling Architecture.
"""

from typing import Dict, Any

def fragile_external_api_tool(location: str) -> str:
    if location.lower() == "invalid_city":
        raise ValueError("Location not found in database")
    elif location.lower() == "timeout_city":
        raise TimeoutError("External service timeout after 5000ms")
    return f"Data for {location}: OK"

class RobustToolExecutor:
    @classmethod
    def safe_execute(cls, tool_name: str, location: str) -> Dict[str, Any]:
        try:
            result = fragile_external_api_tool(location)
            return {"status": "SUCCESS", "data": result}
        except ValueError as e:
            return {"status": "ERROR_BAD_INPUT", "fallback_message": f"Could not find '{location}'."}
        except TimeoutError as e:
            return {"status": "ERROR_TIMEOUT", "fallback_message": f"Weather tool timed out."}
        except Exception as e:
            return {"status": "ERROR_UNKNOWN", "fallback_message": f"Tool execution failed: {e}"}

def run_demo():
    print("=== Module 8: Tool Error Handling & Fallbacks Demo ===")
    
    test_locations = ["London", "invalid_city", "timeout_city"]

    for loc in test_locations:
        res = RobustToolExecutor.safe_execute("fragile_tool", loc)
        print(f"Location: '{loc}' -> Status: {res['status']} | Output: {res.get('data') or res.get('fallback_message')}")

if __name__ == "__main__":
    run_demo()
