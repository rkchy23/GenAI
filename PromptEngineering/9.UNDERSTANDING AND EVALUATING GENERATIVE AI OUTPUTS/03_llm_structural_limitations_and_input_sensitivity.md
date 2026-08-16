# Module 3: LLM Structural Limitations & Input Sensitivity

When evaluating AI systems, we need to go beyond simply spotting wrong answers. We must act like detectives and trace the failure back to its source. 

Is the model's knowledge out of date? Did it lose information in the middle of a long prompt? Was it even capable of accessing the required information? 

Understanding the structural constraints and input sensitivities of Large Language Models (LLMs) allows us to design better tests, interpret output quality, and write robust prompts.

---

## 1. Structural Limitations

No matter how advanced an LLM is, it is fundamentally shaped by the data and architecture on which it was trained. These structural limitations impact output quality in predictable ways.

### Limitation 1: Stale Knowledge (Knowledge Cutoff)
* **What it is**: Base LLMs are trained on static datasets up to a specific cutoff date. After that point, they do not "know" how the world has changed.
* **Real-World Impact**:
  * **Tax regime example**: If a user asks, *"What will my salary deduction be under the new tax regime if my salary is 10 LPA?"*, a base model whose training cutoff was before the tax policy update might compute an incorrect figure based on the old tax regime, having no clue about the changes.
  * **Compliance and Finance**: A compliance bot might cite a law that was recently amended, or a financial tool might analyze stock trends while missing the last quarter's earnings.
* **Takeaway**: Outdated responses are not always hallucinations; they are often the result of expired static knowledge.

### Limitation 2: No Real-Time Sensing
* **What it is**: Base models do not have active eyes or ears. They cannot browse the web, check APIs, query databases, or read system sensors unless we explicitly wire them to external tools.
* **Real-World Impact**:
  * **Weather example**: If you ask a base model, *"What's the weather in Mumbai right now?"*, it cannot tell you. It might say, *"Mumbai typically has a humid climate..."* or guess based on historic averages.
* **Evaluation best practice**: When benchmarking models for tasks requiring live data, check if the system successfully triggers the external tool (e.g., a weather API) rather than guessing. Penalize models that make up specific facts when they do not have live access.

### Limitation 3: Context Window Boundaries
* **What it is**: Every LLM has a strict limit on the number of tokens (words, characters, and formatting symbols) it can process at one time. If you exceed this context window, the model will either throw an error or start dropping earlier parts of the input.
* **Real-World Impact**:
  * **Lost in the middle**: In long inputs (like a 120-page document), models often suffer from degraded reasoning and might miss key clauses buried in the middle or early pages.
  * **Chat memory loss**: In a customer support session, the model might forget troubleshooting steps discussed at the beginning of the conversation.

---

## 2. Input Sensitivity

Even if a model has fresh knowledge, access to tools, and plenty of space in its context window, you can still get wildly different outputs just by asking the question a slightly different way. 

Language models are non-deterministic, probability-based systems. This makes them highly sensitive to small shifts in how inputs are phrased, ordered, or layered.

```mermaid
graph TD
    A[Input Sensitivity] --> B[Prompt Phrasing Effects]
    A --> C[Order Effects in Few-Shot Prompts]
    A --> D[Instruction Hierarchy Conflicts]
    
    B --> B1["Minor wording changes alter tone, length, or facts"]
    C --> C1["The last example in a list dominates model behavior"]
    D --> D1["Conflict between System Prompts, User Inputs, and Tool Templates"]
```

### 1. Prompt Phrasing Effects
Minor wording tweaks can lead to major shifts in tone, length, and detail.
* **Example**:
  * *Prompt A*: `"Tell me about World War II."` (Invites general, narrative-heavy storytelling).
  * *Prompt B*: `"List three key political events from World War II in bullet points."` (Demands structured, concise precision).
* **Takeaway**: If you do not control for phrasing in your test cases, you might misjudge a model's true capability.

### 2. Order Effects in Few-Shot Prompts
When using few-shot prompting (giving the model examples of correct behavior before asking a new question), the order of those examples matters. LLMs learn patterns from what they just read, and the most recent example (the one placed right before the final question) often dominates the model's behavior.
* **Example**: If you train a customer support bot with three prior examples—one empathetic, one factual, and one humorous—and the humorous one is last, the bot is much more likely to generate a humorous response to the user's query, even if it is inappropriate for a serious complaint.
* **Takeaway**: Example order can shift the level of detail, response structure, and what information the model prioritizes first.

### 3. Instruction Hierarchy Conflicts
Modern AI systems build prompts using multiple layers:
1. **System Prompt**: Set by the developer (e.g., *"Be helpful and concise."*).
2. **User Input**: Entered by the user (e.g., *"Give me a detailed, page-long explanation."*).
3. **Tool Wrapper**: Programmatically appended (e.g., *"Respond in Markdown only."*).

When these layers request conflicting things, the model must choose which instructions to prioritize.
* **Example**: If a developer's system prompt dictates extreme brevity, but the user explicitly asks for a detailed, step-by-step tutorial, the model might produce a short, unhelpful summary because the system instruction took precedence.
* **Takeaway**: Conflicting instruction layers lead to inconsistent behavior and make evaluations difficult if the prompt stack is not fully transparent.
