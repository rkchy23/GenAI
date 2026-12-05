"""
01_function_calling_lifecycle.py
--------------------------------
Demonstrates:
1. Function Schema Declaration (OpenAI Tool format).
2. Model Tool Choice & JSON Argument Extraction.
3. Code Execution & Tool Response Ingestion back into LLM.
"""

import json
from typing import Dict, Any

WEATHER_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_current_weather",
        "description": "Get real-time weather information for a specified city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name, e.g. London"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
            },
            "required": ["city"]
        }
    }
}

def execute_get_current_weather(city: str, unit: str = "celsius") -> str:
    return f"Weather in {city}: 22°C, Clear Sky."

def run_demo():
    print("=== Module 8: Function Calling Lifecycle Demo ===")
    
    user_query = "What is the weather in Tokyo right now?"
    print(f"[Step 1: User Query]: '{user_query}'")

    llm_tool_call_response = {
        "id": "call_990011",
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "arguments": '{"city": "Tokyo", "unit": "celsius"}'
        }
    }
    print(f"[Step 2: LLM Tool Call]: Function={llm_tool_call_response['function']['name']}")
    print(f"  Arguments: {llm_tool_call_response['function']['arguments']}")

    args = json.loads(llm_tool_call_response['function']['arguments'])
    tool_output = execute_get_current_weather(**args)
    print(f"[Step 3: Tool Execution Result]: '{tool_output}'")

    final_answer = "The current weather in Tokyo is 22°C with clear skies."
    print(f"[Step 4: Final LLM Answer]: '{final_answer}'")

if __name__ == "__main__":
    run_demo()
