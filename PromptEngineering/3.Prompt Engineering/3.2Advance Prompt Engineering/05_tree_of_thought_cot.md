<style>
    /* ===================================================
   Modern Markdown Documentation Theme
   Inspired by GitHub + VS Code Dark
=================================================== */

:root{
    --bg:#0d1117;
    --card:#161b22;
    --border:#30363d;

    --text:#e6edf3;
    --muted:#8b949e;

    --blue:#58a6ff;
    --green:#3fb950;
    --yellow:#d29922;
    --red:#f85149;
    --purple:#bc8cff;
    --cyan:#79c0ff;

    --code-bg:#161b22;
    --inline-code:#79c0ff;
}

body{
    background:var(--bg);
    color:var(--text);
    font-family:
        "Segoe UI",
        Roboto,
        Helvetica,
        Arial,
        sans-serif;

    line-height:1.8;
    max-width:1100px;
    margin:auto;
    padding:50px;
}

/* ===========================================
   HEADINGS
=========================================== */

h1{
    color:var(--blue);
    border-bottom:3px solid var(--blue);
    padding-bottom:12px;
    margin-top:60px;
    font-size:42px;
}

h2{
    color:var(--green);
    border-left:6px solid var(--green);
    padding-left:15px;
    margin-top:45px;
    font-size:30px;
}

h3{
    color:var(--yellow);
    margin-top:35px;
    font-size:24px;
}

h4{
    color:var(--purple);
    margin-top:30px;
}

/* ===========================================
   PARAGRAPH
=========================================== */

p{
    font-size:18px;
    color:var(--text);
}

/* ===========================================
   LISTS
=========================================== */

ul{
    margin-left:25px;
}

li{
    margin:10px 0;
}

/* ===========================================
   TABLES
=========================================== */

table{
    width:100%;
    border-collapse:collapse;
    margin:30px 0;
    overflow:hidden;
    border-radius:10px;
}

th{
    background:#1f6feb;
    color:white;
    padding:15px;
    text-align:left;
}

td{
    background:#161b22;
    padding:14px;
    border:1px solid #30363d;
}

tr:nth-child(even){
    background:#21262d;
}

/* ===========================================
   BLOCKQUOTE
=========================================== */

blockquote{
    border-left:6px solid var(--blue);
    background:#161b22;
    padding:20px;
    border-radius:8px;
    color:#c9d1d9;
    margin:25px 0;
}

/* ===========================================
   CODE BLOCK
=========================================== */

pre{
    background:var(--code-bg);
    border-radius:10px;
    border:1px solid var(--border);
    padding:20px;
    overflow:auto;
    font-size:15px;
}

code{
    font-family:
        Consolas,
        "Courier New",
        monospace;
}

:not(pre)>code{
    background:#21262d;
    color:var(--inline-code);
    padding:4px 8px;
    border-radius:6px;
}

/* ===========================================
   HORIZONTAL LINE
=========================================== */

hr{
    border:none;
    height:2px;
    background:#30363d;
    margin:60px 0;
}

/* ===========================================
   LINKS
=========================================== */

a{
    color:#58a6ff;
    text-decoration:none;*
}

a:hover{
    text-decoration:underline;
}

/* ===========================================
   NOTES
=========================================== */

.note{
    background:#0f3d2e;
    border-left:6px solid #3fb950;
    padding:20px;
    border-radius:8px;
}

.warning{
    background:#472800;
    border-left:6px solid #d29922;
    padding:20px;
    border-radius:8px;
}

.danger{
    background:#4b1113;
    border-left:6px solid #f85149;
    padding:20px;
    border-radius:8px;
}

/* ===========================================
   SCROLLBAR
=========================================== */

::-webkit-scrollbar{
    width:10px;
}

::-webkit-scrollbar-thumb{
    background:#444;
    border-radius:10px;
}

::-webkit-scrollbar-track{
    background:#111;
}

/* ===========================================
   MERMAID DIAGRAMS STYLING (DARK MODE)
=========================================== */
.mermaid {
    background: #0d1117 !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363d;
    margin: 30px 0;
    display: flex;
    justify-content: center;
}

.mermaid svg {
    max-width: 100% !important;
    height: auto !important;
}

/* Nodes Background & Borders */
.mermaid .node rect,
.mermaid .node circle,
.mermaid .node polygon,
.mermaid .node path,
.mermaid .node ellipse {
    fill: #161b22 !important;
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}

/* Node Text Color */
.mermaid .node .label,
.mermaid .node text,
.mermaid .node span,
.mermaid .node div {
    color: #e6edf3 !important;
    fill: #e6edf3 !important;
}

/* Default Subgraphs (Clusters) */
.mermaid .cluster rect {
    fill: #0d1117 !important;
    stroke: #30363d !important;
    stroke-width: 2px !important;
}

.mermaid .cluster .label,
.mermaid .cluster text {
    fill: #8b949e !important;
    color: #8b949e !important;
    font-weight: bold !important;
}

/* Custom Colored Subgraphs (Red/Green) */
.mermaid .cluster[id*="Without_RAG"] rect,
.mermaid .cluster[id*="Static_Embeddings"] rect {
    fill: #2d1a1a !important;
    stroke: #f85149 !important;
}
.mermaid .cluster[id*="Without_RAG"] .label,
.mermaid .cluster[id*="Without_RAG"] text,
.mermaid .cluster[id*="Static_Embeddings"] .label,
.mermaid .cluster[id*="Static_Embeddings"] text {
    fill: #f85149 !important;
    color: #f85149 !important;
}

.mermaid .cluster[id*="With_RAG"] rect,
.mermaid .cluster[id*="Contextual_Embeddings"] rect {
    fill: #0f3d2e !important;
    stroke: #3fb950 !important;
}
.mermaid .cluster[id*="With_RAG"] .label,
.mermaid .cluster[id*="With_RAG"] text,
.mermaid .cluster[id*="Contextual_Embeddings"] .label,
.mermaid .cluster[id*="Contextual_Embeddings"] text {
    fill: #3fb950 !important;
    color: #3fb950 !important;
}

/* Connecting Lines & Arrows */
.mermaid .edgePath .path {
    stroke: #8b949e !important;
    stroke-width: 1.8px !important;
}

.mermaid .marker,
.mermaid marker {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}

/* Edge Labels (Text on Lines) */
.mermaid .edgeLabel text,
.mermaid .edgeLabel span {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
}

.mermaid .edgeLabel rect {
    fill: #0d1117 !important;
    stroke: none !important;
}

/* Timeline & Sequence Diagram Specifics */
.mermaid .actor {
    stroke: #30363d !important;
    fill: #161b22 !important;
}
.mermaid text.actor {
    fill: #e6edf3 !important;
    stroke: none !important;
}
.mermaid .actor-line {
    stroke: #30363d !important;
}
.mermaid .messageLine0,
.mermaid .messageLine1 {
    stroke: #8b949e !important;
}
.mermaid #arrowhead {
    fill: #8b949e !important;
}
.mermaid .note {
    fill: #161b22 !important;
    stroke: #30363d !important;
}
.mermaid .noteText {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
}
.mermaid .section {
    stroke: #30363d !important;
    fill: #0d1117 !important;
}

/* ===========================================
   CODE BLOCKS HIGH CONTRAST (DARK MODE FIX)
=========================================== */
pre, pre code {
    color: #e6edf3 !important;
}

/* Ensure variables, operators, and punctuation are readable in dark mode */
.token.operator,
.token.punctuation,
.token.property,
.token.variable,
.token.class-name,
.token.constant,
.token.symbol,
.token.tag,
.token.attr-name,
.token.selector,
.token.namespace,
.token.plain-text,
.hljs-variable,
.hljs-template-variable,
.hljs-attribute,
.hljs-tag,
.hljs-regexp,
.hljs-link,
.hljs-name,
.hljs-selector-id,
.hljs-selector-class,
.hljs-punctuation,
.hljs-operator {
    color: #e6edf3 !important;
}

.token.punctuation,
.hljs-punctuation {
    color: #8b949e !important; /* Muted grey for brackets/colons */
}
</style>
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
