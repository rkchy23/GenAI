# Module 5: Tree of Thought (ToT) & Prompting Matrix

## Objective
By the end of this module, you will be able to:
- Explain the limitations of linear reasoning (CoT, Self-Consistency) on complex search problems.
- Describe the architecture and four core components of the **Tree of Thought (ToT)** framework.
- Implement search strategies (BFS, DFS) using model-guided evaluation and backtracking.
- Select the appropriate advanced prompting strategy based on task complexity.

---

## The Limitations of Linear Reasoning

Chain of Thought and Self-Consistency operate on a **linear reasoning model**. The LLM starts at token $A$, generates intermediate tokens $B \to C \to D$, and outputs the final answer.

```
Linear (CoT):        [Input] ➔ [Thought A] ➔ [Thought B] ➔ [Thought C] ➔ [Final Answer]
```

However, if the model makes a logical error at **Thought A**:
- It cannot detect the error midway.
- It cannot backtrack to try an alternative path.
- It blindly propagates the error, leading to a wrong final answer.

For complex planning tasks, creative writing, or mathematical puzzles (like the Game of 24 or Sudoku), a single linear line of thought is insufficient. These problems require exploring multiple alternatives, checking intermediate progress, and backtracking when a path leads to a dead end.

---

## What is Tree of Thought (ToT)?

**Tree of Thought (ToT)** is a prompting framework that structures the LLM's reasoning process as a branching tree of intermediate steps ("thoughts"). It allows the model to generate multiple alternative paths, evaluate the viability of each path, and use classic search algorithms to navigate them.

```mermaid
graph TD
    Input[Input] --> ThoughtA[Thought A]
    ThoughtA --> ThoughtB1[Thought B1]
    ThoughtA --> ThoughtB2[Thought B2]
    ThoughtA --> ThoughtB3[Thought B3]
    
    ThoughtB1 --> DeadEnd1[Dead End - Backtrack]
    ThoughtB2 --> ThoughtC2[Thought C2]
    ThoughtC2 --> FinalAnswer[Final Answer]
    ThoughtB3 --> DeadEnd2[Dead End - Backtrack]
    
    style DeadEnd1 fill:#f85149,stroke:#30363d,stroke-width:1px,color:#fff
    style DeadEnd2 fill:#f85149,stroke:#30363d,stroke-width:1px,color:#fff
    style FinalAnswer fill:#3fb950,stroke:#30363d,stroke-width:1px,color:#fff
```

---

## The Four Pillars of Tree of Thought

To implement a Tree of Thought workflow, you need four core components:

### 1. Thought Decomposition
Break the overall task into distinct, sequential steps (nodes). A single "thought" should be a short, evaluation-friendly reasoning step (e.g., one equation, one paragraph outline, or one logical deduction).

### 2. Thought Generator (Proposal)
At each node, instruct the model to propose multiple candidate thoughts for the next step.
- *Example prompt:* *"Given the numbers [4, 9, 1, 8], list 3 possible mathematical operations you could perform next."*

### 3. State Evaluator (The Critic)
Instruct the model to evaluate the viability of each proposed candidate. The evaluator acts as a heuristic function, scoring each branch (e.g., *Sure / Maybe / Impossible*, or a scale of 1-10).
- *Example prompt:* *"Given the goal is 24, evaluate if the state (9 - 4 = 5) can reach 24 using the remaining numbers [1, 8]. Rate it as 'Sure', 'Maybe', or 'Impossible'."*

### 4. Search Algorithm (The Navigator)
An external script or structural prompt guides the traversal of the tree using search algorithms:
- **Breadth-First Search (BFS):** Proposes all candidates for a level, evaluates them all, keeps only the top $N$ scoring candidates, and discards the rest before exploring the next level. (Best for constant-width planning).
- **Depth-First Search (DFS):** Explores a single path down to the final level. If the evaluator flags a node as *Impossible* (a dead end), the system **backtracks** to the parent node and initiates exploration down a different branch. (Best for deep exploration with constraint solving).

---

## Use Cases for Tree of Thought
- **Creative Writing & Novel Outlining:** Proposing multiple plot directions, evaluating them for character consistency, and backtracking if a plot line creates a contradiction.
- **Complex Logistics Planning:** Mapping routes, evaluating traffic/cost variables, and backtracking on inefficient routes.
- **Logical Puzzles & Code Debugging:** Exploring multiple alternative code structures or math operations, verifying syntax/correctness at each step, and adjusting direction.

---

## Choosing the Right Prompting Strategy

| Strategy | Reasoning Model | Evaluation | Best For | Complexity Cost |
| :--- | :--- | :--- | :--- | :--- |
| **Zero-Shot / Few-Shot** | Direct Input ➔ Output | None | Simple tasks (formatting, translating, basic categorization). | Low (1 API call) |
| **Chain of Thought (CoT)** | Linear step-by-step | None | Medium tasks requiring mathematical or logical steps. | Medium (1 API call, more tokens) |
| **Self-Consistency** | Multiple linear paths | Majority Vote | Factual, math, or classification tasks where stability is critical. | High ($N$ API calls) |
| **Tree of Thought (ToT)** | Branching, backtracking | Node evaluation | Planning, strategic decision-making, and deep search puzzles. | Very High (Multiple recursive calls) |
