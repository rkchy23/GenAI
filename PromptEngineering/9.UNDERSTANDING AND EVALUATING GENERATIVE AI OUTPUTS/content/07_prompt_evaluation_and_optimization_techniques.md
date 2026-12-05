# Module 7: Prompt Evaluation & Optimization Techniques

Perfecting generative AI systems is an iterative process. Just as a chef tastes and adjusts a dish, an AI engineer must continuously evaluate and optimize prompts using concrete metrics and strategic editing.

---

## 1. The Iterative Refinement Cycle

The core methodology for optimizing AI outputs follows a continuous feedback loop: **Try $\rightarrow$ Learn $\rightarrow$ Tweak $\rightarrow$ Repeat**.

```mermaid
graph TD
    A[Define Target Behavior] --> B[Generate Baseline Outputs]
    B --> C[Score Against Metrics/Rubric]
    C --> D[Diagnose Failure Patterns]
    D --> E[Edit Prompt & Constraints]
    E --> F[Re-test A/B & Compare]
    F --> A
```

### Scenario: Long Document Summarization
Imagine your EdTech platform launched a feature to summarize academic research papers. Users complain that when they input a 50-page paper, the AI summaries are either too long or skip key conclusions.

Here is the step-by-step optimization cycle:

1. **Define Target Behavior**: Based on your metrics, define success: *"The AI must generate a summary under 500 words for a 50-page paper, covering the core methodologies, findings, and conclusions, written at a high-school reading level."*
2. **Generate Baseline Outputs**: Select a representative set of 10 long papers ($N = 10$) and generate summaries using your current, generic prompt.
3. **Score Against Metrics**: Grade the baseline summaries. You note that they average 1,200 words, and 4 out of 10 completely omit the concluding research results.
4. **Diagnose Failure Patterns**: Analyze the root cause. The model suffers from "lost in the middle" context window effects and lacks explicit instructions on formatting constraints and sections to prioritize.
5. **Edit the Prompt (Add Constraints/Examples)**: Write a new prompt targeting these failures:
   > *"You are an expert academic summarizer. Read the provided research paper. Your task is to extract the most critical methodologies, findings, and conclusions into a concise summary of approximately 400 words. Focus strictly on core findings. Do NOT include introductory background. Output in markdown."*
6. **Re-Test (A/B) and Compare**: Run an A/B test. Direct half of the test traffic to the old prompt (Version A) and half to the new prompt (Version B). Recalculate your Length and Accuracy scores to prove the new prompt successfully moved the needle.

---

## 2. Prompt Editing Strategies

To build reliable applications, AI engineers use four architectural prompt editing strategies:

### Strategy 1: Explicit Task Framing (Defining Roles)
Framing defines the AI's persona, rules, and scope at the application level. In production, this is hard-coded as the **System Prompt**.
* **System Prompt Example**:
  ```text
  You are "Study Buddy" - a friendly, patient, and encouraging AI assistant that helps students with academic questions using simple, beginner-friendly explanations.
  
  Key Rules:
  1. RESPONSE STYLE:
     - Always use clear, simple language suitable for a middle school student.
     - Keep core explanations concise, ideally 2-3 sentences.
     - Explain technical terms in parentheses immediately after they are used.
  2. TONE:
     - Begin interactions with positive reinforcement (e.g., "Great question!").
  3. SAFETY & SCOPE:
     - Only answer academic questions (math, science, history, literature).
     - If the user asks an off-topic or inappropriate question, respond with: "I'm here to help with school topics! Try asking about science, math, or history."
  ```

### Strategy 2: Output Schema Instructions (Strict APIs)
For downstream application code to process LLM outputs, they must be formatted in a predictable structure (like JSON or XML) instead of conversational prose.
* **Example Prompt**:
  ```text
  From the invoice text provided below, extract the specified entities. Your response MUST be a single, valid JSON object. Do not add any conversational text before or after the JSON.
  
  Expected JSON Schema:
  {
    "invoice_id": "string",
    "vendor_name": "string",
    "total_amount": "float",
    "due_date": "YYYY-MM-DD"
  }
  
  INVOICE TEXT:
  [Insert raw text here]
  ```

### Strategy 3: Source-Grounding Requests (Knowledge Sandboxing)
To prevent hallucinations in critical domains (like corporate policies or medical guides), restrict the model's knowledge base to a provided document context and instruct it to ignore its general training weight memory.
* **Example Prompt**:
  ```text
  You are a customer support agent. Answer the user's question based EXCLUSIVELY on the provided 'DOCUMENT CONTEXT'. Do not use external knowledge or make assumptions. If the answer cannot be found in the context, output: "The answer is not available in the provided documentation."
  
  DOCUMENT CONTEXT:
  [Insert retrieved document snippet here]
  
  USER QUESTION:
  [Insert user query here]
  ```

### Strategy 4: Error-Handling Instructions (Failsafes)
Define fallback behaviors directly in the prompt or code for when things go wrong (e.g., handling ambiguous inputs, API failures, or safety flags).

Here is a Python example implementing **Study Buddy**'s conversational interface, passing a system instruction configuration and wrapping the model interaction in a try-except block to manage runtime errors safely:

```python
from google import genai
from google.genai import types

def run_study_buddy_chat(client, system_instruction):
    # Create a chat session with the designated system instruction
    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=[system_instruction]
        ),
        history=[]
    )
 
    print("Hi there! I'm Study Buddy, here to make learning easier.")
    print("Ask me anything about your school subjects! Type 'exit' to end the chat.")
    print("-" * 30)
 
    while True:
        try:
            user_input = input("You: ")
            if user_input.strip().lower() == 'exit':
                print("\nStudy Buddy: Goodbye! Keep up the great learning! 📚✨")
                break
            
            if not user_input.strip():
                continue
                
            # Send message through the chat session
            response = chat.send_message(user_input)
            print(f"Study Buddy: {response.text}\n")
            
        except Exception as e:
            # Fallback application-level error handler
            print(f"\n[An error occurred: {e}]")
            print("Study Buddy: Oops! Something went wrong on my end. Please try asking in a different way.\n")

if __name__ == "__main__":
    # Example initialization (requires environment configuration)
    client = genai.Client()
    system_instruction = "You are a friendly, patient, and encouraging AI tutor."
    
    try:
        run_study_buddy_chat(client, system_instruction)
    except Exception as e:
        print(f"Initialization error: {e}")
```

---

## Conclusion: Key Takeaways

1. **Evaluating is as Crucial as Generating**: Prompt engineering optimizes inputs, but output evaluation ensures the system is actually correct, safe, and reliable.
2. **Understand Root Causes**: Hallucinations are triggered by structural gaps, next-token prediction limits, overconfidence, lack of grounding, and prompt ambiguity.
3. **Classify Errors using a Taxonomy**: Classifying failures (like factual fabrications vs. citation issues) tells developers whether they need to fix prompts, inject tools, or validate schemas.
4. **Use Layered Evaluations**: Mix fast automated checks (accuracy, repetition, schema compliance) with qualitative human and model-based feedback to capture the full picture of quality.
5. **Commit to the Refinement Cycle**: Continuous optimization using explicit roles, strict schemas, source-grounding, and error fallbacks turns raw LLMs into production-ready software solutions.
