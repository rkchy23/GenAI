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
    text-decoration:none;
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

# Session 2: Prompt Formatting and Grounding

Even when your retriever extracts highly relevant context chunks, passing them to the generator as a messy, unstructured string can cause the LLM to hallucinate or miss details. 

**Prompt formatting** is the final crucial step. It regulates how context is presented to control hallucination and ensure answers are factually **grounded**.

---

## 1. Benefits of Structured Prompts

* **Boundary Clarification**: LLMs cannot distinguish between the query, instructions, and reference context unless boundaries are visually separated.
* **Grounded Generation**: Grounding ensures that the generator's response is based solely on the provided context, preventing the model from utilizing its internal training weights to speculate.
* **Token Optimization**: Minimizes boilerplate or duplicate data, maximizing the available context window and reducing API inference costs.

---

## 2. Prompt Formatting Best Practices

### Role Segregation
Separate the context, query, and instructions using explicit block headers or symbols:

```text
CONTEXT:
-----------------------------------
* Applicants must be at least 21 years old.
* Minimum salary is ₹25,000/month.
-----------------------------------

USER QUESTION:
What is the minimum age to apply?

INSTRUCTIONS:
- Answer using ONLY the provided CONTEXT.
- If the answer is not in the context, write: "Not found in context."
- Do not use outside knowledge.

ANSWER:
```

### Reference Labeling
Provide section numbers or source labels so the LLM can navigate and cite the context:

```text
REFERENCE SECTIONS:
====================
Section 1: Age Policy
Applicants must be at least 21 years old.

Section 2: Income Policy
Minimum salary is ₹25,000/month.
====================

USER QUESTION:
List the criteria for personal loans.

INSTRUCTIONS:
- Ground your answer in the Reference Sections above.
- Cite the Section number for each fact.
```

### Hallucination Fallbacks
Include explicit negative constraints. If the query cannot be answered using the provided context, instruct the model to output a fallback string rather than guess:

```text
INSTRUCTIONS:
- If the context does not contain the answer, reply: "Not found in context."
```

---

## 3. Advanced Prompting Techniques

### Few-Shot In-Context Learning
Provide the model with example prompt-response pairs to demonstrate the expected grounding format and tone:

```python
few_shot_prompt = f"""
You are a policy assistant. Answer the user question using ONLY the provided context.

Example 1:
Context: Minimum age is 21 years old.
Question: How old must I be to apply?
Answer: The minimum age is 21 years old.

Example 2:
Context: Minimum salary is ₹25,000.
Question: What is the loan interest rate?
Answer: Not found in context.
---

Now answer the following:
Context: Credit score must be above 700.
Question: What credit score is required?
Answer:
"""
```

### Stepwise Prompts (Chain-of-Thought)
Force the model to reason through the context in logical stages before arriving at the final response:

```python
stepwise_prompt = f"""
Analyze the context to determine loan eligibility. Follow these steps:
Step 1: List all requirements stated in the context.
Step 2: Compare the user profile to each requirement (User: age 23, salary ₹30k, score 750).
Step 3: State if the user is eligible.

Context:
* Age must be 21+.
* Salary must be ₹25,000+.
* Score must be 700+.

Answer:
"""
```

### Multi-Stage Workflows
Instead of using a single LLM call, orchestrate a chain of focused calls to partition the workload:

```mermaid
graph TD
    UserQuery([Original User Query]) --> Stage1[Stage 1: Query Rephrase LLM]
    Stage1 -->|Refined Search Query| Retriever[Retriever Engine]
    Retriever -->|Retrieve Chunks| KB[(Knowledge Base)]
    KB -->|Context Chunks| Stage2[Stage 2: Context Summarizer LLM]
    Stage2 -->|Compressed Context Summary| Stage3[Stage 3: Grounded Answer LLM]
    UserQuery --> Stage3
    Stage3 -->|Accurate, Structured Response| Output([Final Output])

    class Stage1,Stage2,Stage3,Retriever,KB defaultNode;
```

* **Stage 1 (Query Rewriter)**: Clarifies ambiguous queries before retrieval (e.g., rephrasing *"Can I get it after 3 missed EMIs?"* to *"Can a customer get a top-up loan after 3 missed payments?"*).
* **Stage 2 (Summarizer)**: Condenses noisy retrieved chunks into clean bullet points.
* **Stage 3 (Synthesis Generator)**: Combines the query and summarized context to produce the final, verified output.

---

## Pitfalls to Avoid in Prompt Design

| Anti-Pattern | Operational Failure | Resolution |
| :--- | :--- | :--- |
| **No delimiters** | The LLM treats context, instructions, and query as one block, occasionally continuing the context instead of answering. | Wrap context and instructions under clear headings (`CONTEXT:`, `INSTRUCTIONS:`). |
| **Context Overload** | Too many long, redundant chunks confuse the model, causing it to ignore details or hallucinate. | Restrict the chunk count, use smaller chunk sizes, and apply MMR filtering. |
| **Repeating Chunks** | Repetitive context causes the LLM to output circular, redundant responses. | Deduplicate candidates using re-ranking or similarity metrics before prompting. |
| **No Fallback Phrasing** | The LLM will fabricate facts to answer a query when the context lacks information. | Always instruct: *"If the answer is not in the context, write 'Not found in context.'"* |
| **Lack of Grounding Rules** | The model mixes training data with context, leading to inaccurate answers. | Direct the model: *"Use ONLY the provided context. Do not use prior knowledge."* |

---

## Session Summary

* A production RAG pipeline consists of a **Retriever** and a **Generator** working in unison.
* **Chunking** (fixed-size, hierarchical, or semantic) divides large documents into searchable segments while preserving meaning.
* **Similarity metrics** and **score thresholding** select high-quality segments while filtering out noisy, low-value matches.
* **MMR (Maximum Marginal Relevance)** selects chunks that are both relevant to the query and diverse compared to already-selected blocks.
* **Metadata filtering and re-ranking** sorts retrieved candidates by operational rules (like publication recency) before prompting.
* **LangChain and LlamaIndex** automate document splitting, node structuring, indexing, and pipeline orchestration.
