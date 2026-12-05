"""
02_workflow_patterns.py
-----------------------
Demonstrates:
1. Evaluator-Optimizer Pattern (Producer -> Grader -> Revision loop).
2. Parallelization Pattern (Parallel evaluators -> Aggregator).
3. Chaining Pattern (Sequential multi-step pass).
4. Routing Pattern (Intent Classifier -> Specialized Handler).
"""

import asyncio
from typing import Dict, List

# 1. Evaluator-Optimizer Pattern Mock
def evaluator_optimizer_demo(draft_text: str) -> str:
    print("\n=== Pattern 1: Evaluator-Optimizer Workflow ===")
    current_draft = draft_text
    
    for round_num in range(1, 3):
        print(f"Round {round_num} Draft: '{current_draft}'")
        # Grader Check
        if "emojis" in current_draft.lower() or "😊" in current_draft:
            print("Grader: REJECTED (Contains Emojis). Feedback: Remove emojis.")
            current_draft = current_draft.replace("😊", "").replace("🚀", "").strip()
        else:
            print("Grader: APPROVED!")
            break
            
    return current_draft

# 2. Parallelization Pattern Mock
async def parallel_evaluator(material: str) -> Dict[str, str]:
    await asyncio.sleep(0.05)
    return {material: f"Suitability analysis for {material}: Passed criteria test."}

async def parallelization_demo():
    print("\n=== Pattern 2: Parallelization Workflow ===")
    materials = ["Metal", "Polymer", "Ceramic"]
    tasks = [parallel_evaluator(m) for m in materials]
    
    results = await asyncio.gather(*tasks)
    print("Parallel Worker Results:")
    for r in results:
        print(" ", r)
        
    print("Aggregator Synthesizing Final Material Recommendation...")

# 3. Chaining Pattern Mock
def chaining_demo(input_topic: str) -> str:
    print("\n=== Pattern 3: Chaining Workflow ===")
    # Step 1: Outline
    step1_output = f"Outline for {input_topic}: 1. Intro 2. Features 3. Summary"
    print("Step 1 (Outline):", step1_output)
    
    # Step 2: Draft
    step2_output = f"Draft based on [{step1_output}]: Here is the raw content text."
    print("Step 2 (Draft):  ", step2_output)
    
    # Step 3: Revision
    step3_output = f"Revised final text: {step2_output} [Polished & Verified]"
    print("Step 3 (Revision):", step3_output)
    return step3_output

# 4. Routing Pattern Mock
def routing_demo(user_query: str) -> str:
    print("\n=== Pattern 4: Routing Workflow ===")
    ql = user_query.lower()
    
    # Classifier
    if any(w in ql for w in ["learn", "explain", "how"]):
        category = "Educational"
    elif any(w in ql for w in ["best", "vs", "review"]):
        category = "Reviews"
    else:
        category = "Entertainment"
        
    print(f"Router Categorization: Query '{user_query}' -> Category: '{category}'")
    
    # Handler Routing
    if category == "Educational":
        return "Dispatched to Educational Pipeline: Step-by-step breakdown."
    elif category == "Reviews":
        return "Dispatched to Review Pipeline: Pros vs Cons analysis."
    else:
        return "Dispatched to Entertainment Pipeline: High-energy story script."

if __name__ == "__main__":
    evaluator_optimizer_demo("AI Agentic Workflows are awesome! 😊🚀")
    asyncio.run(parallelization_demo())
    chaining_demo("Quantum Computing")
    print(routing_demo("Explain how parallelization workflows work"))
