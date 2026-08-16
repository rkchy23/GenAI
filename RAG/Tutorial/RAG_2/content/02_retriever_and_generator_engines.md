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

# Session 2: Retriever and Generator Engines

To build production-grade RAG systems, we separate the architecture into two clearly defined engines: the **Retriever** and the **Generator**.

---

## Scenario: The Lending Platform Assistant
Imagine you are building an AI assistant for a digital lending platform used by call center agents. The assistant must answer agent questions about:
* Loan eligibility rules
* Credit offer limits
* Required document checklists
* Recent policy updates

This information is scattered across internal manuals, PDF memos, and policy change logs. A static, manually crafted prompt template won't scale. You need a system that can search the documents dynamically, pull context, and generate a fluent, factually correct answer.

---

## 1. The Retriever: Focused Information Access
The retriever's job is to search large document collections efficiently and return only the most relevant passages. 

In practice:
1. **Document Processing**: The document corpus (e.g., policy PDFs) is parsed and divided into smaller text segments (chunks).
2. **Document Indexing**: Each chunk is passed through a pretrained embedding model to generate a dense vector representation. These vectors are stored in a vector database.
3. **Query Encoding**: When a user query arrives, it is embedded using the *same* embedding model to produce a query vector.
4. **Similarity Match**: The database performs a similarity search (typically cosine similarity) between the query vector and document vectors, returning the top-$k$ most similar chunks.

### Example
* **Query**: *"Can a customer apply for another loan within 30 days of their last disbursal?"*
* **Retrieved Context**: Policy clauses detailing disbursal waiting periods, cooling-off exceptions, and system-level validation rules.

---

## 2. The Generator: Fluent, Grounded Output
The generator's job is to receive the retrieved chunks along with the user's query and write a coherent, human-like response.

It uses a sequence-to-sequence language model (such as GPT-4, T5, or Llama) to:
* Synthesize and summarize the retrieved segments.
* Understand the user's intent.
* Generate a response grounded in the context.

### Example
* **Generated Response**: *"According to current policy, borrowers must wait 45 days between loan disbursals. Exceptions apply only to salaried borrowers with pre-approved limits."*

---

## Why Modularity Matters

Splitting retrieval from generation is a necessity for production systems:
* **Decoupled Development**: You can fine-tune your embedding model (retriever) on domain vocabulary without touching the LLM. Conversely, you can swap out the generator model (e.g., upgrading from GPT-3.5 to GPT-4) without rebuilding your vector index.
* **Pipeline Scalability**: The vector database indexes millions of chunks, keeping searches extremely fast. The LLM only processes the top-$k$ retrieved chunks, keeping API costs and inference latency low.
* **Auditability & Compliance**: Because retrieval is a discrete step, you can log exactly which document chunks were retrieved for a given query. If the generator produces an incorrect answer, you can instantly check whether the retriever pulled the wrong documents, or the generator misinterpreted them.

---

## Aligned Vector Space Representation

For semantic retrieval to work, there is one non-negotiable rule: **The query and the document chunks must be embedded into the same vector space.**

```mermaid
graph TD
    subgraph Mismatch ["Mismatched Vector Spaces (FAILURE)"]
        direction LR
        Q1["Query<br>(Embedded by Model A)"] --> QV1["Vector Space A<br>[x1, y1]"]
        D1["Documents<br>(Embedded by Model B)"] --> DV1["Vector Space B<br>[x2, y2]"]
        QV1 -. "Similarity Search fails silently<br>(Coordinates don't align)" .-> DV1
    end

    subgraph Aligned ["Same Vector Space (SUCCESS)"]
        direction LR
        Q2["Query<br>(Embedded by Model A)"] --> QV2["Aligned Space<br>[x, y]"]
        D2["Documents<br>(Embedded by Model A)"] --> DV2["Aligned Space<br>[x, y]"]
        QV2 ==>|Cosine Similarity matches meaning| DV2
    end

    class Mismatch,Aligned defaultNode;
```

### The Alignment Failure Mode
Suppose you index your corporate documents using a general-purpose sentence transformer (Model B), but embed the incoming user query using a custom legal model (Model A). 

Because the models have different architectures and weights, they construct completely different coordinate systems. Even though both outputs are vectors of the same size, they are not semantically aligned:
* **The Symptom**: Cosine similarity calculations will still run and return top matches with high numerical confidence.
* **The Reality**: The retrieved passages will be irrelevant (e.g., pulling KYC policy or EMI default templates instead of co-applicant rights clauses).
* **The Result**: The generator LLM receives incorrect context, causing it to hallucinate.

### Developer Best Practices
1. **Model Consistency**: Always use the exact same embedding model (same version, dimensions, and training checkpoint) to encode both documents and queries.
2. **Domain Relevance**: If your application handles specialized vocabulary (legal, financial, medical), ensure the embedding model is fine-tuned on that specific domain vocabulary to maximize search accuracy.
