# Module 4: Self-Consistency & Self-Consistent CoT

## Objective
By the end of this module, you will be able to:
- Explain why Chain of Thought (CoT) reasoning paths can be inconsistent.
- Define the **Self-Consistency** decoding strategy.
- Implement **Self-Consistent CoT** prompts that utilize majority voting across multiple reasoning paths to improve accuracy.

---

## The Consistency Challenge in LLMs

Because Large Language Models are non-deterministic next-token predictors, they do not think along a single, fixed logical path. When executing multi-step reasoning (like math or coding logic), a model can easily deviate:
- It may choose a low-probability token midway through a calculation.
- It may select an incorrect variable or formula, leading to a wrong final answer despite an initially correct setup.

Even if you use Chain of Thought, running the same prompt three times can produce three different reasoning chains and three different answers.

---

## What is Self-Consistency?

**Self-Consistency** is a prompting and decoding strategy that addresses model inconsistency by generating multiple independent responses to the same query, and then selecting the most frequent final answer (majority voting).

- **Analogy:** You are solving a difficult math problem. To verify your answer, you solve it using three different methods. If you arrive at the same answer each time, you have high confidence in the result. If the answers differ, you inspect your calculations.

### How it works:
1. **Generate Alternatives:** Run the prompt with a temperature setting ($T > 0.5$) to generate multiple (e.g., 5 to 10) independent reasoning paths.
2. **Extract Answers:** Parse the final answer from each generated path.
3. **Majority Vote:** Select the answer that appears most frequently.

---

## Case Study 1: Tax Liability Exemption
Suppose you query the model: *"If my salary is ₹7,00,000 per year, do I have to pay income tax under Indian law? Let's think step by step."*

- **Generation 1:** *"₹7,00,000 is below the ₹10,00,000 bracket, so no tax is needed. Answer: **Yes, the comment is correct**."* (Flawed logic).
- **Generation 2:** *"Standard deduction is ₹50,000, bringing taxable income to ₹6,50,000. Under the new tax slabs, income up to ₹7,00,000 gets a tax rebate under Section 87A. Answer: **Yes, you pay zero tax**."* (Correct logic under the new tax regime).
- **Generation 3:** *"Under Section 87A, a tax rebate is available up to ₹7,00,000 of taxable income under the new regime. Therefore, net tax is zero. Answer: **Yes, net tax is zero**."* (Correct logic).

By running multiple generations, the correct answer (*"Zero tax"* / *"Yes, comment is correct"*) wins the majority vote, overriding the flawed logic generated in the first attempt.

---

## Self-Consistent CoT

**Self-Consistent CoT** combines Chain of Thought prompting with Self-Consistency voting. Instead of just voting on raw answers, we prompt the model to generate detailed step-by-step reasoning for each path, and then vote on the final output.

### Case Study 2: Email Security Vulnerability Classification
> **Prompt:** *"Classify this email as IMPORTANT or NOT IMPORTANT for a software company: 'I have discovered a major security vulnerability in your system. While it is not easy to exploit, it is possible to gain access to user data. Proof of concept attached. Please fix.' Let's think step by step."*

- **Path 1:**
  - *Reasoning:* The email details a security vulnerability and includes a proof of concept. This is a critical security risk.
  - *Classification:* **IMPORTANT**
- **Path 2:**
  - *Reasoning:* The email mentions a vulnerability, but notes it is hard to exploit. Since it is difficult, it is not an immediate threat.
  - *Classification:* **NOT IMPORTANT** (Flawed deduction).
- **Path 3:**
  - *Reasoning:* A report of user data exposure with an attached proof of concept requires immediate engineering action.
  - *Classification:* **IMPORTANT**

#### Voting Result:
- **IMPORTANT:** 2 votes
- **NOT IMPORTANT:** 1 vote
- **Final Output:** **IMPORTANT**

Self-Consistent CoT filters out occasional errors in logic, ensuring the final decision is based on the model's most consistent reasoning pathway.
