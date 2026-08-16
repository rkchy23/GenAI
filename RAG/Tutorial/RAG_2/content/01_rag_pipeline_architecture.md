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

# Session 2: The RAG Pipeline Architecture

## Objectives
By the end of this session, you will be able to:
1. Understand why **chunking** documents is essential for effective retrieval in RAG.
2. Distinguish between **fixed-size, hierarchical, and semantic** chunking strategies.
3. Identify common retrieval pitfalls like **redundancy** and **missing context**.
4. Recognize the value of **overlap, semantic breaks, and metadata** in chunking.
5. Apply retrieval-side strategies such as **similarity metrics, thresholding, MMR, and re-ranking**.
6. Appreciate how advanced frameworks like **LangChain and LlamaIndex** simplify best practices in chunking and retrieval.

---

## The Retriever-Generator Pipeline

Now that we understand what RAG does conceptually, let's look at how it is structured in production systems. 

To build a reliable, interpretable, and scalable RAG system, we split the architecture into two primary components: the **Retriever** and the **Generator**.

### Moving From Simple Prompts to Pipelines

In basic applications, we interact with LLMs by wrapping a query in a simple prompt template:

```python
prompt = f"Answer this question: {user_query}"
response = llm(prompt)
```

This works well only if the LLM already knows the answer from its training data. In production environments where private, specialized, or rapidly changing data is involved, we must retrieve context dynamically:

```python
# 1. Retrieve the most relevant context chunks
docs = retriever.retrieve(user_query)

# 2. Format the context for the LLM
context = format_docs(docs)

# 3. Construct a grounded prompt and generate the response
prompt = f"Using the information below, answer the question:\n{context}\n\nQ: {user_query}"
response = llm(prompt)
```

### The RAG Execution Flow

The following block diagram represents the step-by-step lifecycle of a user query inside a Retriever-Generator pipeline:

```mermaid
graph TD
    User([User Query]) -->|1. Submit Query| R[Retriever Engine]
    R -->|2. Similarity Search| VDB[(Vector Database)]
    VDB -->|3. Retrieve Chunks| R
    R -->|4. Top-K Context Chunks| PE[Prompt Constructor]
    User -->|5. Original Query| PE
    PE -->|6. Unified Structured Prompt| G[Generator LLM]
    G -->|7. Grounded Answer| Output([Grounded Response])

    class R,VDB,PE,G defaultNode;
```

---

## Pitfalls in Naive RAG Systems

Building a production-ready system requires addressing several common failure points on both sides of the pipeline:

### 1. Retriever Pitfalls

Even if you retrieve documents using vector similarity, naive setups often suffer from:

* **Irrelevant or Misleading Retrieval**: Vector similarity can return passages that share vocabulary but differ in meaning.
  * *Example*: Searching for *"loan renewal rules in Tier 2 cities"* might return documents about *"loan approval in rural areas"* because they contain similar felines of terms (loans, rules, areas), even though the business context is completely different.
* **Incomplete Context (Top-K Limitation)**: Retrieving a flat list of the top-5 closest document segments can lead to:
  * Highly redundant passages repeating the same information.
  * Missing critical details that were split across multiple sections.
  * Chunks that the LLM struggles to connect logically because they lack transitional context.
* **Semantic Mismatch**: If queries and documents are not embedded using aligned representations, the retriever fails to connect them. It is akin to asking a question in one language and expecting the retriever to map it to literal word matches in another without understanding translation.

### 2. Generator (LLM) Pitfalls

Once context is retrieved, the generator must synthesize an answer. However:

* **Context Congestion**: If the retrieved context is excessively long, noisy, or poorly structured, the generator can become overwhelmed, leading to vague, contradictory, or incorrect responses. LLMs do not reliably reason across highly repetitive or conflicting passages.
* **Grounded Hallucinations**: Even when provided correct context, generator LLMs may fabricate details, misinterpret numbers, or confuse similar entities. LLMs generate text based on sequential patterns, not factual verification.

---

## Moving Beyond the "Black Box"

Treating a production RAG system as a "black box" makes it impossible to:
1. **Debug Failures**: You cannot identify whether a poor answer is due to a retrieval failure (wrong context) or a generation failure (misinterpreted context).
2. **Scale Efficiently**: You cannot optimize memory footprint, database throughput, or token costs independently.
3. **Explain Outputs**: You cannot provide citations or audit logs to justify model answers, which is crucial for compliance in financial, legal, or medical domains.

To address these limitations, we classify the modular blocks of RAG into four key operational areas:
1. **Pipeline Architectures**: Establishing clean boundaries between retrieval and generation.
2. **Document-Side Strategies**: Organizing, chunking, and indexing knowledge.
3. **Retrieval-Side Search Strategies**: Refining search similarity metrics, diversity filters, and metadata re-ranking.
4. **Prompt Engineering & Grounding**: Formatting prompts to minimize noise and prevent hallucinations.
