# Module 3: Automated Chain of Thought (Auto-CoT)

## Objective
By the end of this module, you will be able to:
- Explain the purpose and architecture of **Auto-CoT** (Automatic Chain of Thought).
- Describe the two execution phases of the Auto-CoT framework.
- Differentiate between Zero-Shot CoT and Auto-CoT Phase 1.

---

## What is Auto-CoT?

While Few-Shot CoT yields high-quality outputs, writing reasoning examples manually is slow and hard to scale. 

**Auto-CoT (Automatic Chain of Thought)** automates this process by instructing the model to generate its own reasoning examples (exemplars) for a task, and then using those self-generated exemplars in a few-shot style prompt to solve new queries.

- **Analogy:** You give a junior analyst a new dataset. Before they work on the real client data, you ask them to create a few mock datasets, analyze them step-by-step, and document their methods. Once they have built this "playbook" during their warm-up, they apply those exact analysis templates to the real client data.

---

## The Two Phases of Auto-CoT

Auto-CoT operates in a two-stage pipeline:

```mermaid
graph TD
    Phase1["Phase 1: Exemplar Generation<br>(Model generates practice problems and solves them step-by-step)"]
    Phase1 --> Phase2["Phase 2: Task Execution<br>(Model uses Phase 1 solutions as few-shot context to solve target query)"]
```

### Phase 1: Exemplar Generation (The Warm-up)
We ask the model to generate a set of representative questions and their step-by-step solutions for a specific domain.

- **Prompt to Model:** *"Generate 3 distinct math word problems about compound interest, and solve each step-by-step showing your reasoning."*
- **Model Output:** The model draws on its training data to generate three Compound Interest questions, mapping out the mathematical deductions for each.

### Phase 2: Task Execution (The Test)
We take the questions and step-by-step solutions generated in Phase 1, format them as few-shot exemplars, append the new user query at the end, and run the prompt.

The model reads its own reasoning examples as context, absorbs the formatting and logical structure it just generated, and applies it to solve the real target query.

---

## Zero-Shot CoT vs. Auto-CoT Phase 1

At first glance, Auto-CoT Phase 1 looks like Zero-Shot CoT because you are prompting the model with no examples. However, the execution intent is completely different:

| Feature | Zero-Shot CoT | Auto-CoT Phase 1 |
| :--- | :--- | :--- |
| **Primary Goal** | Solves the final target query directly in one shot. | Generates a set of practice problems and reasoning guides. |
| **Target Query** | Injected into the prompt. | Not yet introduced to the model. |
| **Method** | Relies on the model's default reasoning pathway. | Forces the model to actively bootstrap and define its own thinking template. |
| **Output Use** | Delivered to the end user. | Fed back into the prompt for Phase 2. |
