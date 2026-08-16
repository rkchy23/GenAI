# Module 1: Introduction to Advanced Prompting & Chain of Thought (CoT)

## Objective
By the end of this module, you will be able to:
- Identify the five primary limitations of basic prompting (Zero-shot, Few-shot, Role-based) on complex tasks.
- Explain the concept of **Chain of Thought (CoT)** prompting.
- Describe how reasoning cues (like *"Let's think step by step"*) shift the model's token prediction behaviors.

---

## Moving Beyond Basic Prompting

In basic prompting, we use task-level instructions:
- **Zero-Shot:** *"Summarize this text."*
- **Few-Shot:** Showing 1 or 2 static input-output examples.
- **Role-Based:** *"Act as an expert copywriter."*

These techniques work well for simple, direct tasks. However, when a task requires logical deduction, multi-step planning, or complex decision-making, basic prompting fails. To get reliable outputs on difficult problems, we must prompt the model to **reason and think**, not just **guess**.

---

## Limitations of Basic Prompting

### 1. Zero Reasoning Path (Blind Guessing)
Without a designated reasoning path, LLMs attempt to jump directly from the prompt to the final answer, which often leads to errors on logical puzzles.

- **Prompt:** *"A man has 4 sons. Each son has a sister. How many children does he have?"*
- **Basic Response:** *20* (Incorrect calculation: $4 \text{ sons} \times 4 \text{ sisters} = 16 + 4 \text{ sons} = 20$)
- **Correct Answer:** **5** (All four sons share the same sister).

### 2. Failure on Multi-Hop Logic
When a problem requires multiple sequential deductions, basic prompting fails to link the steps together.
- **Logical chain:** `It is raining` ➔ `John has no umbrella` ➔ `Exposed to rain` ➔ `Gets wet`.
- Without step-by-step guidance, the model may fail to connect the first premise to the final outcome.

### 3. Lack of Transparency (Black Box)
If a model outputs a final answer of *"42"* or *"Yes"* without explanation, it is impossible to audit its logic. This is highly risky in domains like healthcare, law, finance, and automated decision-making. Humans trust AI systems that show their work.

### 4. Surface-Level Pattern Matching
Basic prompting relies on matching immediate text patterns in the training data rather than applying logical rules. If the wording changes slightly from the training pattern, the model's logic breaks down.

### 5. Shallow Outputs on Open-Ended Problems
For complex tasks like *"Write a strategy to reduce pollution using AI"*, basic prompts yield generic, shallow responses because the model does not plan, outline, or evaluate alternatives before writing.

---

## What is Chain of Thought (CoT)?

**Chain of Thought (CoT)** prompting is a technique that encourages a language model to break down a complex query, execute intermediate reasoning steps, and explain its logic before arriving at the final answer.

### The Intern Analogy
Imagine you ask two interns: *"How many pens do we need for a 3-day workshop if each participant needs 2 pens per day, and we expect 25 participants?"*
- **Intern A:** *"150"*
- **Intern B:** *"25 participants × 2 pens/day = 50 pens/day. 50 pens/day × 3 days = 150 pens."*

You naturally trust Intern B because they show their work, making it easy to spot calculation errors or verify the logic. CoT brings this same explainable reasoning to LLMs.

---

## How CoT Works Internally (Reasoning Cues)

LLMs are auto-regressive next-token predictors. They do not possess a separate reasoning module; they simply match text patterns.

When you append a reasoning cue like:
> *"Let's think step by step."*

The model's attention mechanism is directed toward logical patterns in its training data. Because the phrase *"Let's think step by step"* is heavily associated with structured, multi-step math and logic solutions in its training corpus, the model shifts its prediction probabilities to output an explanation before outputting the final answer.
