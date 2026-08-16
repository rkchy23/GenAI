# Module 4: Foundational Prompting Techniques

## Objective
By the end of this module, you will be able to:
- Define and implement the four foundational prompting techniques: **Zero-Shot**, **One-Shot**, **Few-Shot**, and **Role-Based** prompting.
- Identify the advantages and limitations of each technique.
- Compare and contrast Few-Shot (example-driven) and Role-Based (persona-driven) prompting.

---

## The Prompting Spectrum

The amount of context or guidance you provide in a prompt determines how accurately the model executes your task. This ranges from providing no examples to demonstrating complex patterns.

---

## 1. Zero-Shot Prompting (No Examples)
You ask the model to perform a task relying solely on its pre-trained knowledge, without providing any examples.

*   **Analogy:** Telling a new customer support employee: *"Reply to this customer email,"* without showing them any template files or past ticket logs.
*   **Example Prompt:**
    ```text
    Translate this sentence to French: 'The weather is nice today.'
    ```
*   **Pros:** Quick, simple, and highly flexible for standard or general tasks.
*   **Cons:** Unpredictable on highly specialized tasks or custom structures.

---

## 2. One-Shot Prompting (One Example)
You provide the model with exactly one example input-output pair before asking it to solve a new query.

*   **Analogy:** Showing a student a single completed thank-you note before asking them to write their own.
*   **Example Prompt:**
    ```text
    Convert the sentence to passive voice.

    Input: 'The chef cooked the meal.'
    Output: 'The meal was cooked by the chef.'

    Input: 'The teacher praised the student.'
    Output:
    ```
*   **Pros:** Rapidly shows the model the required formatting or syntax without flooding context.
*   **Cons:** One example might not provide enough context for complex logical reasoning or edge cases.

---

## 3. Few-Shot Prompting (Multiple Examples)
You include multiple (typically 2 to 5) input-output examples in your prompt before appending the final query.

*   **Analogy:** Giving a copywriter 3 or 4 sample Instagram captions to show the desired style, hashtag frequency, and tone before they write a new post.
*   **Example Prompt:**
    ```text
    Translate the English phrases to Spanish:

    1. Hello ➔ Hola
    2. Good morning ➔ Buenos días
    3. Thank you ➔ Gracias

    4. What time is it? ➔
    ```
*   **Pros:** Highly effective for teaching custom schemas, data extraction patterns, and complex classification structures.
*   **Cons:** Incurs higher input token costs and manual preparation time.

---

## 4. Role-Based Prompting (Persona Definition)
You assign the AI a specific persona, background, or job title (e.g., Recruiter, Attorney, Chef) to shape its tone and knowledge depth.

*   **Analogy:** If you ask a medical question:
    - A *Doctor* provides detailed medical terminology and clinical steps.
    - A *Teacher* explains using simple analogies and diagrams.
    - A *Parent* explains with comfort and basic care.
    - The role alters the communication style and depth.
*   **Example Prompt:**
    ```text
    You are a career counselor. Recommend job roles for a candidate with a mechanical engineering degree and strong communication skills.
    ```

---

## Comparison Matrix: Few-Shot vs. Role-Based

| Aspect | Few-Shot Prompting | Role-Based Prompting |
| :--- | :--- | :--- |
| **Core Method** | **Example-driven** (shows patterns). | **Persona-driven** (defines character). |
| **Purpose** | Teaches formatting, syntax, and structural patterns. | Adjusts vocabulary complexity, domain knowledge, and tone. |
| **Strengths** | Enforces consistent structure. | Adds depth and matches specific professional domains. |
| **Best For** | Data classification, translation, JSON schema generation. | Career advice, code reviews, email drafting, teaching. |
| **Limitations** | Performance relies on exemplar quality. | Model can sometimes produce rigid or overly stereotypical responses. |
| **Combination** | **Yes:** Combine them (e.g., *"You are a French teacher [Role]. Translate: Hello ➔ Bonjour [Few-Shot]"*). |
