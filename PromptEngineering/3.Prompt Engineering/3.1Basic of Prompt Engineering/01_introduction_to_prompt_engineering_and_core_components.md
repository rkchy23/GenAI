# Module 1: Introduction to Prompt Engineering & Core Components

## Objective
By the end of this module, you will be able to:
- Explain what a **prompt** is and why it acts as a steering wheel for LLMs.
- Contrast basic inputs with engineered inputs to understand why prompt structure matters.
- Identify and implement the 4 core components of a well-structured prompt (Role, Instruction, Input, Output Format).

---

## What is a Prompt?

A **prompt** is the natural language instruction or input you submit to a Large Language Model (like ChatGPT, Gemini, or Claude) to generate a text completion. It represents your interface to guide the model's behavior, retrieve data, or format text.

### The Restaurant Food Order Analogy
Imagine you walk into a restaurant, sit down, and tell the waiter:
> "Get me food."

The waiter will look confused. *"What kind of food? Vegetarian or non-vegetarian? Spicy or mild? Starter or main course?"* Because you gave an extremely vague input, you will likely get a random dish that does not match your appetite.

Now, instead, you say:
> "I would like a spicy paneer tikka starter, served hot, and a glass of lemon soda. Make sure the drink is not too salty."

Because of this detail, the waiter knows exactly what to bring, and you get exactly what you imagined.

Similarly, if you type a basic query:
> "Explain photosynthesis."

You receive a generic, textbook-style explanation. But if you refine the prompt to:
> "Explain photosynthesis to a 12-year-old using emojis and a simple story."

The model adapts its tone and content structure, outputting an engaging narrative tailored to the requested context.

---

## Why Prompt Engineering Matters

**Prompt Engineering** is the craft of writing structured, precise, and context-aware instructions to guide LLMs to produce high-quality, relevant, and creative responses. 

Even the most advanced language models require clear directions. You are not changing the model's weights—you are optimizing how you communicate with it.

### Prompt Comparison: Climate Change
*   **Prompt A (Unengineered):**
    ```text
    Tell me something about climate change.
    ```
    *Result:* A surface-level overview of greenhouse gases and rising temperatures.
*   **Prompt B (Engineered):**
    ```text
    Act as an environmental journalist. Write a 200-word report explaining the recent rise in global temperatures, incorporating statistics and real-world examples.
    ```
    *Result:* A focused, professional, and data-dense news report.

---

## The 4 Core Prompt Components

A well-structured prompt contains four logical components. Including these components prevents the model from generating off-track responses:

```text
[Role (Persona)] ➔ [Instruction (Goal)] ➔ [Input Context] ➔ [Output Format Schema]
```

### 1. Role (Who should the AI be?)
Assigning a persona tells the model which sector of its training data to prioritize, aligning its tone and reasoning level.
*   *Analogy:* Telling an actor in a play: *"You are playing a strict judge in a courtroom."* Their posture and voice instantly shift to project authority.
*   *Example:* `"You are a senior UX designer reviewing a wireframe."`

### 2. Instruction (What should the AI do?)
The core task, command, or action you want the AI to perform.
*   *Example:* `"Summarize the following text in two bullet points"` or `"Translate this paragraph into Spanish."`

### 3. Input (What data does it need?)
The raw text, dataset, email, or question the model needs to process. Without input context, the model is forced to guess, leading to generic or hallucinated text.
*   *Example:* `[Paste candidate resume here]` or `[Paste customer support transcript]`.

### 4. Output Format (How should the answer look?)
Specifies the layout, length, tone constraints, or file schema of the final response.
*   *Example:* `"Format the response as a valid JSON object with keys: 'name' and 'skills'"` or `"Keep the response under 280 characters in a tweet style."`

---

## Putting It All Together: The Career Coach Prompt

Let's combine all four components into a single structured prompt:

```text
[ROLE]
You are a professional career coach with over 10 years of experience helping software developers.

[INSTRUCTION]
Review the following candidate resume and suggest three specific improvements to make it stand out for Product Management roles.

[INPUT]
Resume: [Insert candidate resume text here]

[OUTPUT FORMAT]
Provide your suggestions as a numbered list. Keep the response under 150 words, using a constructive and encouraging tone.
```
