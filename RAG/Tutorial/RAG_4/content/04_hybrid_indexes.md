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
    margin: 30px auto;
    max-width: 750px;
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

# Module 4: Hybrid Indexes

## 1. Hybrid Indexes — The Best of Both Worlds
So far, we’ve looked at:
* **Dense indexes**, where every vector is a precise floating-point representation of meaning (capturing the conceptual "vibes").
* **Sparse indexes**, where we preserve raw, keyword-level sharpness (exact lexical overlaps).

### The Trouble
* Dense indexes understand meaning, but they sometimes hallucinate relevance when documents are semantically related but don't address the specific intent.
* Sparse indexes catch exact words, but fail when a query uses synonyms, acronyms, or slightly different phrasing.

A **hybrid index** is like hiring two detectives: one with a poetic sense for context (dense), and the other with a sharp memory for specific keywords (sparse). When a query comes in, they both run off, retrieve their candidate lists, and merge their outputs into a combined rank list.

### Why Hybrid?
* **More Robust**: Handles both semantic ("tell me roughly") and lexical ("tell me exactly") queries seamlessly.
* **Synonym Friendly**: Dense vectors pull in related concepts while sparse keywords provide factual anchors.
* **Recall + Precision Balance**: Dense widens the net (high recall), and sparse tightens the catch (high precision).

---

## 2. Implementing Hybrid Indexes in Pinecone
In Pinecone, you can store both dense values and sparse values inside a **single record** in a unified index. This allows you to perform dense-only, sparse-only, or blended hybrid queries against the same dataset.

### Index Initialization
```python
from pinecone import Pinecone, ServerlessSpec

pc = Pinecone(api_key=API_KEY)
HYBRID_INDEX = "hybrid-docs"

if HYBRID_INDEX not in [ix.name for ix in pc.list_indexes()]:
    pc.create_index(
        name=HYBRID_INDEX,
        dimension=384,        # dimension of dense vectors (e.g., MiniLM)
        metric="cosine",      # distance metric for dense search
        spec=ServerlessSpec(cloud="aws", region="us-east-1")
    )
hy = pc.Index(HYBRID_INDEX)
```

### Upserting Blended Records
```python
vectors_hybrid = []
for i, d in enumerate(docs):
    # Convert sparse scipy matrix row to Pinecone format
    sp = csr_row_to_pinecone(X[i]) 
    
    vectors_hybrid.append({
        "id": d["id"],                  # canonical ID
        "values": dense[i].tolist(),    # dense embedding float list
        "sparse_values": sp,            # sparse token indices and weights
        "metadata": {
            "file_name": d["file_name"],
            "created_at": d["created_at"],
            "type": "hybrid"
        }
    })
hy.upsert(vectors=vectors_hybrid)
```

---

## 3. Querying a Hybrid Index
You can query the index in three different modes:

### A. Dense-Only Query (Semantic)
```python
q_dense = emb_model.encode([query], convert_to_numpy=True, normalize_embeddings=True)[0].tolist()
res_dense = hy.query(
    vector=q_dense,
    top_k=5,
    include_metadata=True
)
```

### B. Sparse-Only Query (Lexical)
```python
q_row = tfidf.transform([query])
q_sparse = csr_row_to_pinecone(q_row)
res_sparse = hy.query(
    sparse_vector=q_sparse,
    top_k=5,
    include_metadata=True
)
```

### C. Blended Hybrid Query (Alpha Weighting)
We use a parameter $\alpha \in [0, 1]$ to scale the weights of the dense and sparse scores:
* $\alpha = 1.0$: Purely dense search.
* $\alpha = 0.0$: Purely sparse search.
* $\alpha = 0.5$: Balanced split.

```python
alpha = 0.5
q_dense_w = (np.array(q_dense) * alpha).tolist()
q_sparse_w = {
    "indices": q_sparse["indices"],
    "values": [v * (1 - alpha) for v in q_sparse["values"]]
}

res_hybrid = hy.query(
    vector=q_dense_w,
    sparse_vector=q_sparse_w,
    top_k=5,
    include_metadata=True
)
```

---

## 4. Retrieval Flow in Hybrid Search
```mermaid
graph TD
    Query([User Query]) --> Embed[Dense Embedding Model]
    Query --> Sparse[Sparse TF-IDF / SPLADE Parser]
    
    Embed -->|Dense Vector| Pinecone{"Pinecone Hybrid Index"}
    Sparse -->|Sparse Vector| Pinecone
    
    Pinecone -->|"Score Blend: alpha * Dense + (1-alpha) * Sparse"| Merge[Score Aggregator]
    Merge --> Results([Top K Results])
```
