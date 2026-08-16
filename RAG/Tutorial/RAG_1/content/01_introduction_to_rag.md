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

# Session 1: Introduction to RAG & Text Representation

## Objectives
By the end of this session, you will be able to:
1. Explain what **Retrieval-Augmented Generation (RAG)** is and why it matters in modern AI systems.
2. Describe how RAG combines searching for relevant content with natural language generation.
3. Differentiate between **parametric** (model-internal) and **non-parametric** (external knowledge base) memory.
4. Understand the limitations of tokens and traditional Bag of Words/TF-IDF methods for finding relevant information.
5. Define **vector embeddings** and explain how they help measure similarity between queries and documents.
6. Retrieve relevant documents using semantic search and sentence embeddings.
7. List and describe common strategies for selecting and summarizing relevant information in RAG pipelines.

---

## Introduction to RAG

Imagine you are chatting with an AI and ask, *"What are the health benefits of yoga?"* The AI doesn’t just guess from what it remembers from its training data. Instead, it searches for the most relevant, up-to-date information, then explains it to you as if it’s a human expert.

How does it do that? That’s the core secret of **RAG**.

```mermaid
graph TD
    subgraph Without_RAG [Without RAG]
        U1["User Query<br>'What is our leave policy?'"] --> L1["LLM Generator<br>(Relies on internal training data)"]
        L1 --> A1["Generic / Outdated Answer<br>'Please check with your HR...'"]
    end

    subgraph With_RAG [With RAG]
        U2["User Query<br>'What is our leave policy?'"] --> R["Retriever<br>(Searches internal database/docs)"]
        R --> C["Relevant Context Chunks<br>'Contractors get 12 days leave...'"]
        C --> G["LLM Generator<br>(Reads Query + Context Chunks)"]
        U2 --> G
        G --> A2["Accurate & Grounded Answer<br>'Contractors get 12 days...'"]
    end
```

### What is Retrieval-Augmented Generation (RAG)?
Most people believe that Large Language Models (LLMs) like ChatGPT or Gemini "know everything." But here is the reality:
> LLMs are like super-smart students who have read millions of books—but even they cannot remember everything, especially recent news or your company's private files.

This is where RAG comes in.

RAG is a framework where the AI doesn't just rely on its static memory. Instead, it **retrieves** the most relevant information from a large set of documents or an external database, then uses that retrieved information to **generate** a clear, accurate, and context-grounded answer.

$$\text{RAG} = \text{Search (Retriever)} + \text{Generation (Generator)}$$

* **Search (Retriever)**: The AI first finds the most useful pieces of information from a massive library—such as a database, a local knowledge base, or the internet.
* **Generation (Generator)**: Next, the AI weaves those pieces of information together into a fluent, human-like answer.

---

## Why Does RAG Matter?
* **More Up-to-Date**: RAG lets AI answer questions about yesterday's news or your company files—information that was not part of the model's static training data.
* **More Accurate**: It significantly reduces **hallucinations** (where the AI makes things up) by anchoring responses to actual source documents.
* **More Personalized/Secure**: It can answer using private enterprise data without requiring the costly retraining or fine-tuning of a custom model.

### Scenario: The Value of RAG in Action
An HR manager at a big firm needs the exact vacation policy for contract workers. She asks the company's AI assistant, which is powered by RAG:
1. The assistant searches the latest HR database.
2. It retrieves the *2024 Contract Staff Policy*.
3. It generates the response: *"According to the 2024 policy, contract workers are eligible for 12 days of paid leave per year."*

**Without RAG**, the assistant might have replied with a generic, outdated, or completely fabricated answer:
> *"Contract employees may have different leave entitlements compared to full-time staff. Generally, leave policies can vary depending on the organization. Please check with your HR department for details."*

### Why does this happen?
When an LLM responds without RAG, it doesn't lookup facts in a database. Instead, it predicts the next most likely words based on patterns learned during its training. The AI isn't pulling from your company's actual documents; it is simply predicting a generic, plausible-sounding response based on similar questions in its training set.
