# Module 3: The Art of Prompt Crafting (Wording & Constraints)

## Objective
By the end of this module, you will be able to:
- Differentiate between Prompt Structuring and Prompt Crafting.
- Apply five core crafting techniques (Clarity, Specificity, Tone/Style, Depth, Intent Framing) to adjust model behavior.
- Write prompts that set explicit mathematical, formatting, or contextual constraints.

---

## Structure vs. Crafting

*   **Prompt Structuring:** Organizing the prompt layout (Role ➔ Task ➔ Input ➔ Format).
*   **Prompt Crafting:** The semantic choice of words, phrasing, and constraints within that structure to refine the response.

### The Lawyer Analogy
Suppose you seek legal advice. 
*   **Structured but Poorly Crafted Statement:**
    > "I need legal advice regarding a property issue. Is it bad if there is something wrong with the papers or like if it is fake?"
    *(Vague, lacks direction)*.
*   **Structured and Well-Crafted Statement:**
    > "Can you walk me through the legal steps to verify a land title in Delhi? Highlight three common documentation red flags I should check."
    *(Specific jurisdiction, clear scope, directed output)*.

---

## Five Core Crafting Techniques

### 1. Clarity and Conciseness
LLMs perform best when instructions are direct and free of filler words.

*   **Vague Prompt:**
    ```text
    Tell me something helpful about exam prep.
    ```
    *(The model must guess what "helpful" means)*.
*   **Clear Prompt:**
    ```text
    Give me 3 practical tips to stay focused while studying for exams.
    ```
    *(Direct, specific count, clear context)*.

### 2. Specificity (Target Audience & Context)
Specify who, what, why, and for whom the response is intended. This defines the boundaries of the model's response.

*   **Vague Prompt:**
    ```text
    Write a welcome message.
    ```
*   **Specific Prompt Examples:**
    *   ```text
        Write a professional thank-you email to an interviewer for a marketing manager role.
        ```
    *   ```text
        Write an encouraging welcome message for new graphic design interns joining our team.
        ```

### 3. Tone and Style Control
You can instruct the model to adopt specific styles or mimic characters to alter the complexity and presentation of its vocabulary.
*   **Tone Modifiers:** `"Use a friendly, conversational tone,"` `"Be concise and formal,"` or `"Make it playful and quirky for a Gen Z audience."`
*   **Style Shifts:** `"Explain neural networks like I am 10 years old"` vs. `"Summarize this privacy policy in a formal legal tone."`

### 4. Depth and Constraints (Capping Verbosity)
Capping the output prevents the model from generating long paragraphs of text when a brief answer is desired.
*   **Constraints to Use:** Word counts, paragraph limits, character limits, or numbered points.
*   **Examples:**
    *   ```text
        List 5 pros and cons of electric vehicles, keeping each point under 15 words.
        ```
    *   ```text
        Summarize this article in exactly 3 bullet points.
        ```

### 5. Intent Framing (Set the Thinking Mode)
Define how the model should approach the task conceptually. This is useful for open-ended brainstorming, reviews, or sensitive communication.
*   **Intent Frames:** `"You are brainstorming, do not finalize ideas,"` `"Provide critical but constructive feedback,"` or `"Act as a devil's advocate."`
*   **Example Prompt:**
    ```text
    Analyze this startup proposal. Suggest three potential risks—do not list any benefits yet.
    ```
