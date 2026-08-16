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

# Session 3: Introduction to Vector Databases

## Objectives
By the end of this session, you will be able to:
1. Explain why precomputing and storing embeddings is essential for scalable semantic search.
2. Describe how vector databases store embeddings, metadata, and perform similarity search using Approximate Nearest Neighbor (ANN) indexes.
3. Differentiate between traditional database indexing methods and vector indexing in high-dimensional spaces.
4. Evaluate trade-offs between exact and approximate nearest neighbor search in terms of latency and recall.
5. Implement a basic vector search workflow using FAISS and Pinecone for storing and querying embeddings.

---

## The Challenge of Real-Time Semantic Scaling

In our RAG pipelines so far, we have assumed document embeddings simply "exist" during similarity matching. However, in production environments with millions of records, generating document embeddings on the fly for every incoming query is computationally impossible.

### Scenario: Naive Scaling Bottleneck
Suppose a lending firm manages a corporate knowledge base containing:
* **$2,000,000$ documents** (policies, internal logs, customer FAQs, memos).
* Each document is formatted to a standard chunk size of **$500$ tokens**.
* The selected embedding model outputs a **$768$-dimensional vector** of floating-point numbers ($\sim 3 \text{ KB}$ per vector).

If we attempt to search this database naively:
1. **On-the-fly Ingestion**: Encoding all 2 million documents dynamically for a single user query would require 2 million calls to the embedding model. At an average inference latency of $\sim 100 \text{ ms}$ per batch call, calculating embeddings for a single search would take:
   $$2,000,000 \times 0.1\text{ s} = 200,000\text{ s} \approx 55.56\text{ hours} \approx 2.31\text{ days}$$
2. **Brute Force In-Memory Scan**: Performing linear scans ($O(N)$ complexity) against 2 million stored vectors in memory to calculate cosine similarities on every query requires massive CPU cycles, leading to high latency spikes.

### Operational Bottlenecks:
* **High Latency**: Search queries must return context in milliseconds, not hours.
* **Prohibitive Cost**: Re-embedding document corpora repeatedly translates to high API compute costs.
* **Compute Spikes**: Memory and processor utilization scales linearly with the number of query sessions.
* **Index Staleness**: Modifying or adding a document requires updating vector entries without locking database tables.
* **Query Limitations**: Filtering queries by metadata constraints (e.g., *"policies from the last 6 months only"*) is difficult without index integration.

---

## The Solution: Precompute and Index

Specialized **Vector Databases** solve these bottlenecks by changing how vector embeddings are managed:

```mermaid
graph TD
    subgraph Naive ["Naive Real-Time Scanning (O(N) - Scale Failure)"]
        direction TB
        q1([Query]) --> EmbedQ1["Embed Query"]
        EmbedQ1 --> LoopDocs["For EVERY document in KB:"]
        LoopDocs --> EmbedD1["Embed Document on the fly (Slow + Expensive)"]
        EmbedD1 --> Cosine1["Compute Cosine Similarity"]
        Cosine1 --> Sort1["Sort & Retrieve Top-K"]
    end

    subgraph Vector_DB ["Vector Database Pipeline (ANN - Scalable Production)"]
        direction TB
        subgraph Offline ["Offline Ingestion (Precompute Once)"]
            Docs["Knowledge Base"] --> Chunker["Chunk Documents"]
            Chunker --> Embedder["Embed Chunks"]
            Embedder --> StoreDB[("Vector Database Index")]
        end
        subgraph Online ["Online Querying (Millisecond Search)"]
            q2([User Query]) --> EmbedQ2["Embed Query once"]
            EmbedQ2 --> SearchDB["Approximate Nearest Neighbor (ANN) Match"]
            StoreDB -.-> SearchDB
            SearchDB --> TopK["Top-K Grounded Chunks + Metadata"]
        end
    end

    class Naive,Vector_DB defaultNode;
```

### Core Architecture:
1. **Precompute Once, Search Many Times**: Documents are embedded offline (e.g., incrementally during ingest pipelines or batch schedules) and stored persistently in a dedicated vector index.
2. **Approximate Nearest Neighbor (ANN) Search**: Instead of comparing the query vector against every single vector in the index (brute force), the database navigates structured geometric paths (e.g., HNSW graphs or IVF clusters), resolving matching candidates in milliseconds.
3. **Integrated Metadata Filtering**: Chunks are stored alongside structured metadata (dates, departments, file paths), allowing queries to filter results before or during vector matching.
4. **Dynamic CRUD Maintenance**: Vector indexes support incremental inserts, updates, and deletions of single vector records without rebuilding the entire search layout.

---

## Vector Databases vs. Traditional Databases

| Capability | Traditional Databases (SQL / NoSQL) | Vector Databases |
| :--- | :--- | :--- |
| **Primary Query Type** | Exact matching, relational joins, range queries (`=`, `<`, `>`, `BETWEEN`). | Nearest neighbor similarity matching in high-dimensional continuous space. |
| **Data Types Stored** | Structured rows, columns, tables, or unstructured JSON documents (integers, strings, dates). | High-dimensional numerical vectors (embeddings) + structured metadata. |
| **Indexing Method** | B-Tree, Log-Structured Merge (LSM) Trees, Hash Indexes, Inverted Indexes. | Approximate Nearest Neighbor (ANN) structures (HNSW, IVF, Product Quantization). |
| **Matching Criteria** | Strict boolean logic, character pattern matches, or numerical ordering. | Metric distances in vector spaces (Cosine Similarity, Dot Product, L2/Euclidean distance). |
| **Query Example** | *"Find all loans > ₹50,000 approved after Jan 1."* | *"Find all sections most semantically similar to this user query."* |

### Business Analogy
* **Traditional Database**: Like searching a digital phone book. You look up the exact name `"Sameer Dubey"` to retrieve their phone number. If you search for `"Sam D."`, the query fails unless you define complex wildcard regex patterns.
* **Vector Database**: Like asking a seasoned librarian. You ask for *"books about Sameer's research,"* and the librarian retrieves documents by similar authors, topics, or publications, resolving the meaning rather than just character sequences.
