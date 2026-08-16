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

# Session 3: Traditional Indexing vs. Vector Indexing

To understand why vector indexing is a distinct technical discipline, we must evaluate why traditional indexing structures fail when applied to semantic vector spaces.

---

## 1. What is an Index?

An **index** is an auxiliary data structure built to accelerate query evaluation. Without an index, a database must run a linear scan ($O(N)$ complexity) checking every record to resolve a query.

### Core Index Trade-offs:
* **Write Overhead**: Indexes speed up read operations but increase write latency. Every time a record is inserted, updated, or deleted, the index structures must be updated.
* **Space Constraints**: Storing helper structures increases overall database table size.
* **Selectivity**: An index is highly effective when it points to distinct records (high selectivity, like `user_id`), but is less useful on low-selectivity values (like `gender`).
* **Cardinality**: The number of unique values in a column dictates the index layout (e.g., low cardinality suits bitmap indexes, high cardinality suits B-Trees).

---

## 2. Why Traditional Indexes Fail for Semantics

Traditional indexing structures are designed to match discrete equality or simple range paths. They cannot parse high-dimensional semantic spaces.

```mermaid
graph TD
    subgraph Discrete_Index ["Discrete Indexing (B-Tree - Traditional DB)"]
        direction TB
        B_Root["Root Node<br>(Check: Age <= 30?)"] -->|Yes| B_Left["Left Child<br>(Check: Age <= 21?)"]
        B_Root -->|No| B_Right["Right Child<br>(Check: Age <= 45?)"]
        B_Left -->|Yes| MatchL1["Record ID 1045"]
        B_Left -->|No| MatchL2["Record ID 2038"]
        B_Right -->|Yes| MatchR1["Record ID 4950"]
        B_Right -->|No| MatchR2["Record ID 8932"]
    end

    subgraph Vector_Index ["Vector Indexing (High-Dimensional Space)"]
        direction TB
        Space["Continuous Geometry Space"] --> Vector1["Vector Point A<br>[0.12, -0.45, 0.98...]"]
        Space --> Vector2["Vector Point B<br>[0.14, -0.43, 0.95...]"]
        Space --> Query["Query Vector<br>[0.13, -0.44, 0.97...]"]
        Query -.->|Cosine Similarity| Vector1
        Query -.->|Cosine Similarity| Vector2
        note["Search matches by proximity (angles/distances), not branching paths."]
    end

    class Discrete_Index,Vector_Index defaultNode;
```

### Detailed Index Comparison

| Index Type | Operational Mechanism | Best Suited For | Failure Point for Semantics |
| :--- | :--- | :--- | :--- |
| **B-Tree** | Sorted search tree that splits ranges recursively. | Ordered numbers, exact strings, date ranges. | Embeddings have no natural, linear total order. You cannot sort high-dimensional coordinates sequentially. |
| **Hash Index** | Passes values through a hashing function to map to buckets. | Exact matches (`WHERE id = ?`). | In hashing, similar inputs do not produce similar hashes. A minor string variation yields a completely different address, breaking proximity search. |
| **Bitmap** | Keeps binary arrays representing categorical presence. | Low cardinality states (`WHERE status='ACTIVE'`). | Cannot express continuous angles or document proximity. |
| **Inverted Index (IR)** | Maps keyword strings to lists of document IDs. | Keyword search (Elasticsearch/Lucene). | Misses semantic synonyms. If a user asks for loan *"prepayment rules"*, keyword searches won't retrieve sections using the term *"foreclosure extension"*. |

---

## 3. The Vector Data Model

To resolve semantic matching, vector indexes store dense floating-point arrays alongside reference metadata.

An entry in a vector database follows this structural format:

```json
{
  "id": "policy_04521",
  "vector": [0.0123, -0.0456, 0.9876, 0.1287, -0.0932, 0.4412],
  "metadata": {
    "category": "HR Policy",
    "created_date": "2026-08-11",
    "author": "John Smith",
    "department": "Human Resources"
  },
  "original_text": "Employees are entitled to 20 days of paid leave annually..."
}
```

---

## 4. Search Architectures: Exact vs. ANN

To find the top-$k$ most similar vectors, databases choose between two retrieval patterns:

### 1. Exact Nearest Neighbor Search (Brute-Force)
* **How it works**: Computes the exact metric distance (L2, Cosine) against every single vector in the database, sorting to find top matches.
* **Latency Complexity**: $O(N)$ where $N$ is index size.
* **Pros**: $100\%$ search recall; guarantees finding the absolute closest matches.
* **Cons**: Inefficient at scale; searches take seconds or minutes on large datasets.

### 2. Approximate Nearest Neighbor (ANN) Search
* **How it works**: Pre-groups vectors into geometric neighborhoods (using trees, graphs, or clusters). Traversal algorithms search only the most promising sectors, ignoring the rest.
* **Latency Complexity**: $O(\log N)$ or $O(1)$.
* **Pros**: Extremely fast; query latencies remain under tens of milliseconds even with millions of vectors.
* **Cons**: Introduces a minor loss in retrieval accuracy ($95\% - 99\%$ recall), which is generally acceptable for RAG applications.

In production RAG systems, the standard pattern is to use **ANN** to retrieve a candidate list of a few hundred vectors quickly, apply **precise re-ranking** on those candidates, and serve the final top-$k$ results to the LLM.
