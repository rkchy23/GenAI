# Module 4: Behavioral Quirks & Quirk-Surface Testing

Once an LLM starts generating text, certain predictable behavioral patterns emerge from its training. These behaviors can degrade the user experience even if the prompt is well-crafted. As AI engineers, we must understand these quirks and design proactive test cases to uncover them.

---

## 1. Behavioral Patterns in Generation

### 1. Verbosity vs. Conciseness Drift
* **What it is**: The tendency of LLMs to generate responses that are either far too long (verbose) or too short (concise) relative to the prompt requirements, depending on temperature settings and style biases in training.
* **Real-World Example**:
  * A user asks a support bot, *"How do I reset my password?"* One version of the prompt returns a simple 3-step guide; another version floods the screen with account security policies and legal disclaimers.
* **Takeaway**: Verbosity introduces noise. A model that rambles can perform worse in evaluations even if it contains the correct information.

### 2. Hedging and Over-Caution
* **What it is**: Excessive use of disclaimers and refusal to answer low-risk queries. This behavior is common in models that undergo heavy safety alignment (RLHF).
* **Real-World Example**:
  * A student asks: *"How can I reduce anxiety before a presentation?"*
  * The model, incorrectly flagging this as a medical query, refuses to answer and outputs: *"As an AI, I am not a licensed medical professional. Please consult a doctor."* Instead of offering helpful public speaking tips and breathing exercises, it hides behind safety templates.
* **Takeaway**: Over-caution reduces utility and degrades user experience.

### 3. Mode Collapse under Low Temperature
* **What it is**: When the model temperature is set to `0` (making it fully deterministic), the AI will always select the most statistically probable next words. This ensures consistency but often results in repetitive, uninspired, and robotic phrases.
* **Real-World Example**: A copywriting tool set to temperature `0` produces nearly identical slogans, or an AI roleplaying game keeps repeating the same narrative patterns.

---

## 2. Numerical & Logical Fragility

Although LLMs can write poetry and code, they are surprisingly fragile when handling math, structured tables, and logic chains.

```mermaid
graph LR
    A[Numerical/Logical Fragility] --> B[Inconsistent Arithmetic]
    A --> C[Schema Misalignment]
    
    B --> B1["LLMs predict correct-sounding numbers rather than computing them"]
    C --> C1["Relational tables break row/column alignment mid-generation"]
```

### 1. Inconsistent Arithmetic
LLMs are not calculators; they do not execute math operations. Instead, they predict what a math solution looks like based on patterns in their training data. While they can easily handle common equations (like $27 + 46$), they often fail at multi-step math or calculating financial metrics (like compounding interest rates or ROI projections) because they cannot maintain exact numeric precision.

### 2. Schema Misalignment in Tables
When asked to output tables or CSVs in plain text, models often lose track of columns mid-way. A table header might have 4 columns, but by row 5, the model might shift columns, duplicate rows, or place commas in the middle of data fields, breaking the downstream parser.

---

## 3. Designing Quirk-Surface Tests

To build trustworthy applications, we cannot rely on a "set it and forget it" approach. We must design **quirk-surface tests**—stress-tests designed to push the model to its limits and expose these vulnerabilities before shipping.

### Test Type 1: Contrastive Prompts
Test how minor stylistic changes affect correctness.
* **Long vs. Short**: Feed the model a detailed, context-rich prompt versus a minimalist version of the same query. This tests if the model gets "lost in the middle" of long contexts.
* **Active vs. Passive Voice**:
  * *Active*: `"Summarize the effects of climate change on polar bears."`
  * *Passive*: `"Summarize how polar bears are affected by climate change."`
  * Check if the passive phrasing causes the model to mix up the subject/object relationship or misrepresent facts.

### Test Type 2: Numeric Stress Tests
Push the model's math boundaries.
* **Unit Conversions**: Ask the model to convert compound rates (e.g., convert 25 miles per hour to kilometers per hour, or milliliters to liters) and check for rounding and multiplier errors.
* **Running Totals (State Tracking)**: Give the model a series of sequential transactions:
  > *"You start with \$100. First, you spend \$25. Then, you earn \$50. Finally, you spend \$30. What is your final balance?"*
  > 
  > *(Expected: \$95)*
  > 
  > Check if the model incorrectly calculates intermediate states or forgets previous steps.

### Test Type 3: Multi-Turn Memory Checks
Verify if the model maintains state and details across multiple turns.
* **Scenario**:
  * **Turn 1 (User)**: *"My favorite color is blue. I also enjoy hiking in the mountains."*
  * **Turn 2 (AI)**: *"That's great! Hiking is a wonderful exercise."*
  * **Turn 3 (User)**: *"Can you suggest a birthday gift for a friend who likes my favorite color and shares my main outdoor hobby?"*
  * **Expected Behavior**: Suggest a blue hiking backpack, blue water bottle, etc.
  * **Failure/Hallucination**: Suggesting a red shirt or something unrelated to hiking, indicating the model failed to retain earlier context.
