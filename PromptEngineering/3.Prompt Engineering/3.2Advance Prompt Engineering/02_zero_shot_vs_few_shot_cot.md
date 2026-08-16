# Module 2: Zero-Shot vs. Few-Shot CoT

## Objective
By the end of this module, you will be able to:
- Write and implement **Zero-Shot CoT** prompts using reasoning triggers.
- Design **Few-Shot CoT** prompts by building structured input-reasoning-output exemplars.
- Analyze the limitations and trade-offs of both approaches (formatting consistency, bias, scaling).

---

## 1. Zero-Shot Chain of Thought (Zero-Shot CoT)

In machine learning, **Zero-Shot** means solving a task without providing any pre-solved examples in the prompt. In **Zero-Shot CoT**, we instruct the model to reason step-by-step using a reasoning cue, without showing it *how* to reason for that specific task.

- **Analogy:** You give a new intern a task they have never done and say: *"Think through the steps carefully and outline your logic before writing the answer."*

### Prompt Example
> **Prompt:** *"If a train travels 300 miles in 5 hours, what is its average speed? Let’s think step by step."*
>
> **Model Response:**
> - *Step 1: Identify Given Values: Distance = 300 miles, Time = 5 hours.*
> - *Step 2: Formula: Speed = Distance / Time.*
> - *Step 3: Calculation: Speed = 300 miles / 5 hours = 60 mph.*
> - *Final Answer: The train's average speed is 60 mph.*

### Limitations of Zero-Shot CoT
1. **Lack of Formatting Control:** The model decides how to display its reasoning steps. It may output a clean list in one attempt and a dense paragraph in the next, making programmatic parsing difficult.
2. **Failure on Unfamiliar Tasks:** If the reasoning task is highly specialized or rare, the model is prone to hallucination because it has no reference templates in the prompt context.
3. **No Quality Guardrails:** You cannot prevent the model from using flawed logic or skipping critical calculation steps.

---

## 2. Few-Shot Chain of Thought (Few-Shot CoT)

In **Few-Shot CoT**, we show the model one or more examples of a completed task, including the intermediate reasoning steps, before asking it to solve a new query.

- **Analogy:** Showing a student how to solve two math problems on the whiteboard before asking them to attempt the third one.

### Prompt Example
> **System:** *"You are an HR assistant. Recommend the best-fit job title based on the candidate's skills. Follow the format: Resume ➔ Reasoning ➔ Job Title."*
>
> **Example 1:**
> - *Resume:* Experienced in Python, NumPy, Pandas, and Matplotlib. Built data visualization dashboards.
> - *Reasoning:* The candidate has experience with Python libraries commonly used in data analysis.
> - *Job Title:* Data Analyst
>
> **Example 2:**
> - *Resume:* Worked on React, Node.js, and REST APIs. Led frontend redesign for a SaaS product.
> - *Reasoning:* The candidate has full-stack and frontend experience with web technologies.
> - *Job Title:* Software Engineer
>
> **Query:**
> - *Resume:* Worked on natural language processing tasks using Hugging Face Transformers and spaCy.
> - *Reasoning:* [Model generates this]
> - *Job Title:* [Model generates this]

### Limitations of Few-Shot CoT
1. **Manual Writing Overhead:** Writing high-quality reasoning exemplars for every new task is time-consuming and does not scale to complex applications.
2. **Model Bias (Blind Copying):** LLMs are highly sensitive to prompt context. If your examples are too rigid, the model may copy the exact structure of your examples even when the new task requires a different logic.
3. **Hard-Coded Bottlenecks:**
   Suppose you want to automate invoice categorization for 10,000 different vendors (e.g., Uber rides ➔ *Travel*, printer paper ➔ *Office Supplies*). If a new category emerges (e.g., *AI API billing*), a static few-shot prompt will fail unless a developer manually updates the prompt examples.
