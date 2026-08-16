# Session 3.2: Advanced Prompt Engineering Techniques (Master Guide)

Welcome to the guide for **Session 3.2: Advanced Prompt Engineering Techniques**.

To facilitate learning, revision, and reference, this session has been split into **5 structured submodules**. Each submodule is cleaned of page-break noise and custom HTML/CSS style blocks, contains normalized formatting, features clear diagrams, and uses markdown lists instead of raw symbols.

---

## Session Objectives

By the end of this session, you will be able to:
- Explain why basic prompting fails on complex logic and math tasks.
- Implement **Chain of Thought (CoT)**, **Self-Consistency**, and **Tree of Thought (ToT)** prompts.
- Understand the difference between **Zero-Shot CoT**, **Few-Shot CoT**, and **Auto-CoT**.
- Apply majority voting strategies to filter out logical anomalies and stabilize outputs.
- Construct branching decision structures (BFS and DFS) with backtracking capabilities for search and planning tasks.

---

## Submodule Navigation Index

### 📂 [Module 1: Introduction to Advanced Prompting & Chain of Thought (CoT)](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/3.Prompt%20Engineering/3.2Advance%20Prompt%20Engineering/01_introduction_to_cot.md)
*   **Concepts covered:** Limitations of basic prompts (guesses, multi-hop errors, black-box issues, poor generalization); introduction to CoT; and reasoning cues (*"Let's think step by step"*).
*   **Key focus:** Shifting the model's next-token attention probability metrics.

### 📂 [Module 2: Zero-Shot vs. Few-Shot CoT](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/3.Prompt%20Engineering/3.2Advance%20Prompt%20Engineering/02_zero_shot_vs_few_shot_cot.md)
*   **Concepts covered:** Zero-Shot CoT structure (calculations); Few-Shot CoT structure (HR resume matching); and limitations (manual writing overhead, format inconsistency, example bias, scaling constraints).

### 📂 [Module 3: Automated Chain of Thought (Auto-CoT)](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/3.Prompt%20Engineering/3.2Advance%20Prompt%20Engineering/03_automated_cot.md)
*   **Concepts covered:** The manual example bottleneck; the two phases of Auto-CoT (Exemplar Generation vs. Task Execution); and the junior analyst warm-up dataset analogy.
*   **Key focus:** Difference between Zero-Shot CoT and Auto-CoT Phase 1.

### 📂 [Module 4: Self-Consistency & Self-Consistent CoT](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/3.Prompt%20Engineering/3.2Advance%20Prompt%20Engineering/04_self_consistency_cot.md)
*   **Concepts covered:** Non-deterministic output sampling anomalies; Self-Consistency majority voting mechanics; tax deduction case study; and email security classification.
*   **Key focus:** Combining CoT (step-by-step logic) with Self-Consistency (majority consensus).

### 📂 [Module 5: Tree of Thought (ToT) & Prompting Matrix](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/3.Prompt%20Engineering/3.2Advance%20Prompt%20Engineering/05_tree_of_thought_cot.md)
*   **Concepts covered:** Limitations of linear reasoning; the 4 pillars of ToT (Decomposition, Proposal, Critic, Navigator); BFS vs. DFS search and backtracking.
*   **Key focus:** Prompting strategy matrix to match complexity with costs.
