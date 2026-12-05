"""
01_basic_prompting_techniques.py
--------------------------------
Demonstrates:
1. Zero-shot Prompting.
2. Few-shot Prompting with exemplars.
3. System Persona adoption and JSON output constraint enforcement.
"""

from typing import List, Dict

class PromptTechniquesDemo:
    @staticmethod
    def build_zero_shot_prompt(input_text: str) -> str:
        return f"Classify sentiment of text as Positive, Negative, or Neutral:\nText: '{input_text}'\nSentiment:"

    @staticmethod
    def build_few_shot_prompt(input_text: str) -> str:
        exemplars = [
            ("The product arrived fast and works great!", "Positive"),
            ("It broke after two days of light use.", "Negative"),
            ("The package contains a manual and cable.", "Neutral")
        ]
        prompt = "Classify sentiment based on these examples:\n"
        for text, label in exemplars:
            prompt += f"Text: '{text}' -> Sentiment: {label}\n"
        prompt += f"Text: '{input_text}' -> Sentiment:"
        return prompt

    @staticmethod
    def build_system_persona_prompt(user_query: str, persona: str = "Senior Financial Advisor") -> Dict[str, str]:
        return {
            "system_prompt": f"You are a {persona}. Provide structured, conservative advice.",
            "user_prompt": f"User Request: {user_query}\nFormat output as JSON: {{\"summary\": \"...\", \"recommendation\": \"...\"}}"
        }

def run_demo():
    print("=== Module 3: Basic Prompt Engineering Techniques ===")
    text = "The UI is clean, but customer support took 48 hours to reply."
    
    print("--- 1. Zero-shot Prompt ---")
    print(PromptTechniquesDemo.build_zero_shot_prompt(text))

    print("\n--- 2. Few-shot Prompt ---")
    print(PromptTechniquesDemo.build_few_shot_prompt(text))

    print("\n--- 3. System Persona & Structured JSON Prompt ---")
    res = PromptTechniquesDemo.build_system_persona_prompt("Should I invest in volatile tech stocks?")
    print(f"System: {res['system_prompt']}")
    print(f"User:   {res['user_prompt']}")

if __name__ == "__main__":
    run_demo()
