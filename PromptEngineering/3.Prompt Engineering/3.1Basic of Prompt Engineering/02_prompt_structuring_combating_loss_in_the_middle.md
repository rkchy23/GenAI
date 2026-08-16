# Module 2: Prompt Structuring: Combating "Loss in the Middle"

## Objective
By the end of this module, you will be able to:
- Explain the **"Loss in the Middle"** phenomenon in Large Language Models.
- Implement four concrete prompt structuring strategies to preserve key instructions.
- Deconstruct complex single-turn prompts into multi-turn, chained prompt pipelines.

---

## What is the "Loss in the Middle" Phenomenon?

When you read a long message, your attention is typically highest at the beginning, dips in the middle, and peaks again at the very end. 

Large Language Models (which process input token-by-token using self-attention mechanisms) behave similarly. Studies show that LLMs are highly sensitive to information placed:
- At the **beginning** of the prompt (priming effect).
- At the **end** of the prompt (recency bias).

If a critical instruction, constraint, or fact is placed in the **middle** of a long prompt (especially prompts containing large document contexts or long chat histories), the model is prone to overlooking it.

```text
Model Attention Curve:
   High                   High
   (Start)               (End)
    \                     /
     \                   /
      \                 /
       \               /
        \_____________/
             Low
           (Middle)
```

---

## Four Strategies to Mitigate "Loss in the Middle"

### 1. Place Critical Instructions Early
Put your primary directives at the very beginning of the prompt instead of burying them after background descriptions.

*   **Vague/Middle Placement (Unoptimized):**
    ```text
    We are writing a blog. It should focus on mental health tips. Keep the tone friendly and use emojis. The length should be under 200 words.
    ```
*   **Early Instruction (Optimized):**
    ```text
    Write a friendly, 200-word blog post about mental health tips using emojis.
    ```

### 2. Repeat Key Constraints at the End (Recency Bias)
Models pay high attention to the final tokens they ingest before generating a response. Repeating your absolute constraints at the end of the prompt serves as a reminder.

*   **Example Prompt:**
    ```text
    Summarize the following document in exactly 3 bullet points:

    [Insert 1,000-word document here]

    Reminder: Provide exactly 3 short bullet points.
    ```

### 3. Use Explicit Structural Formatting
Use Markdown headings, bold text, numbered lists, and visual separators (like `---` or XML tags like `<input></input>`) to help the attention mechanism isolate instructions from data.

*   **Example Prompt:**
    ```text
    Your Task:
    1. Translate the input text to French.
    2. Keep the tone casual.

    Input Text:
    "We are looking forward to our vacation."
    ```

### 4. Decompose Long Prompts into Multi-Turn Calls
Instead of cramming 4 or 5 instructions into a single prompt, break the task down into a sequential chain of smaller API requests.

*   **Long Prompt (Less Effective):**
    ```text
    Summarize this article, extract three key metrics, draft a tweet based on it, and explain why this matters—all in a friendly tone under 150 words.
    ```
    *Risk:* The model is overwhelmed and misses formatting constraints or blends the tasks.

*   **Decomposed Chain (Highly Effective):**
    *   **Turn 1:**
        ```text
        Summarize the following article in three bullet points: [text]
        ```
    *   **Turn 2 (Feed output from Turn 1):**
        ```text
        Based on this summary, write a friendly tweet under 280 characters.
        ```
    *   **Turn 3:**
        ```text
        Explain in two sentences why this topic is important to developers.
        ```
    *   *Result:* Each task is isolated and completed with high accuracy.
