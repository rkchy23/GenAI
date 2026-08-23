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

# Module 1: Dense Indexes

## Objective
By the end of this session, students will be able to:
1. Explain the differences between dense, sparse, and hybrid indexes, and when to use each in a retrieval pipeline.
2. Describe how quantization works and its role in scaling vector search without significant accuracy loss.
3. Understand the role of rerankers in improving retrieval quality and how they integrate into multi-stage search pipelines.
4. Discuss latency optimization techniques, including caching and batch similarity searches, and how Pinecone automates parts of this process.
5. Compare Pinecone and FAISS in terms of query caching, batching, and scalability.

---

## Introduction to Types of Indexes
Up to this point, we’ve been working with dense indexes in FAISS — like HNSW and IVF — where:
* Every document is converted into a dense vector using a model such as `all-MiniLM-L6-v2`.
* Queries are also converted into vectors using the same model.
* Retrieval is done by similarity matching (cosine similarity or inner product) between the query vector and document vectors.
* The index (HNSW, IVF) is optimized to quickly find the most similar vectors without scanning them all.

This approach excels at semantic search — finding documents that are related in meaning even if they don’t share the exact same keywords.

---

## 1. Dense Indexes: Capturing Semantic Meaning
Dense indexes store dense vectors—numerical representations where every dimension contains meaningful information about the semantic relationships within data. These vectors typically range from 100-1000 dimensions and are generated by machine learning models like BERT, OpenAI's text-embedding models, or Sentence Transformers.

### Key Characteristics of Dense Vectors
* Every dimension contains a non-zero value representing learned features.
* Capture semantic meaning and contextual relationships.
* Excel at understanding synonyms, paraphrases, and conceptual similarity.
* Generated by neural networks trained on large text corpora.

Dense indexes enable semantic search, where queries like *"buying a car"* can match documents containing *"purchasing an automobile"* even without exact keyword overlap.

### Popular Dense Vector Models
* **OpenAI Embeddings**: e.g., `text-embedding-3-small` or `text-embedding-3-large` via the OpenAI API.
* **Google Gemini Embeddings**: via `models/embedding-001` from the Google Generative AI API.
* **Pinecone Serverless Dense Embeddings**: Pinecone’s own hosted dense vector services.
* **SentenceTransformers**: e.g., `all-MiniLM-L6-v2`, `multi-qa-mpnet-base-dot-v1`.
* **Cohere Embeddings**: e.g., `embed-english-v3.0` or `embed-multilingual-v3.0`.
* **Hugging Face Transformers**: e.g., `bert-base-uncased`, `distilroberta-base`.
* **Anthropic Claude Embeddings (beta/private)**: upcoming dense embedding model variants.
* **Nomic Embeddings**: e.g., `nomic-embed-text-v1.5` from Nomic AI.

---

## 2. Dense Index Types in FAISS
Here are the popular dense indexes in FAISS:
* **IndexFlatL2**: Exact search using Euclidean distance (L2).
* **IndexFlatIP**: Exact search using inner product (cosine similarity when vectors are normalized).
* **IndexHNSWFlat**: Graph-based Approximate Nearest Neighbor (ANN) search using HNSW over raw vectors.
* **IndexIVFFlat**: Inverted File (IVF) index for approximate search over raw vectors.
* **IndexIVFPQ**: IVF with Product Quantization for large-scale memory-efficient search.
* **IndexIVFSQ8**: IVF with 8-bit Scalar Quantization to reduce memory usage while keeping speed.
* **IndexIVFScalarQuantizer**: IVF with configurable scalar quantizers (like SQ4, SQ8).

| Index Type | Distance Metric | Exact / Approximate | Key Idea | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **IndexFlatL2** | L2 (Euclidean) | Exact | Stores all vectors, brute-force search | Small datasets where accuracy is critical |
| **IndexFlatIP** | Inner Product (Cosine if normalized) | Exact | Brute-force search using inner product | Small datasets, semantic similarity with normalized vectors |
| **IndexHNSWFlat** | L2 / IP | Approximate | Graph-based ANN search (HNSW) | Medium-large datasets where speed is important |
| **IndexIVFFlat** | L2 / IP | Approximate | IVF clustering, search only relevant clusters | Large datasets where memory is not an issue |
| **IndexIVFPQ** | L2 / IP | Approximate | IVF + Product Quantization for compression | Very large datasets with limited RAM |
| **IndexIVFSQ8** | L2 / IP | Approximate | IVF + 8-bit scalar quantization | Large datasets needing balance between speed and memory |
| **IndexIVFScalarQuantizer** | L2 / IP | Approximate | IVF + configurable scalar quantization (e.g., SQ4, SQ8) | Memory-constrained environments with large datasets |

---

## 3. Visualizing FAISS Indexing Strategies

To help understand how each index structures the vector space, review the following explanations, examples, and diagram flows.

### A. Exact / Brute-Force Indexes (`IndexFlatL2` and `IndexFlatIP`)
* **The Analogy**: Imagine looking for a specific folder in a filing cabinet by pulling out and reading *every single* folder in order. It takes longer as the cabinet grows, but you are 100% guaranteed to find the absolute best match.
* **How it works**: Compares the query vector against every single vector in the index.
* **Block Diagram**:

```mermaid
flowchart TD
    Q([Query Vector Q]) --> |Scan & Calculate Distance| V1[Vector 1]
    Q --> |Scan & Calculate Distance| V2[Vector 2]
    Q --> |Scan & Calculate Distance| V3[Vector 3]
    Q --> |Scan & Calculate Distance| VN[Vector N]
    V1 --> Rank[Sort all by similarity]
    V2 --> Rank
    V3 --> Rank
    VN --> Rank
    Rank --> TopK[Return EXACT Top-K]
```

---

### B. Graph-Based Indexes (`IndexHNSWFlat`)
* **The Analogy**: Like a highway system. To travel across the country, you start on the fast express highway (Layer 2) with huge gaps between exits. When you get close, you drop to the state route (Layer 1), and finally, you exit onto the local city streets (Layer 0) to locate the exact house.
* **How it works**: Traverses multi-layer graphs using greedy routing to quickly zoom in on neighbors.
* **Block Diagram**:

```mermaid
flowchart TD
    Start([1. Start at top layer entry point]) --> |Highway Hop| NodeA["Centroid Node A (Layer 2)"]
    NodeA --> |Zoom close, drop down| NodeB["Centroid Node B (Layer 1)"]
    NodeB --> |Zoom closer, drop down| NodeC["Centroid Node C (Layer 0)"]
    NodeC --> |Detailed local neighborhood scan| Results([Return approximate nearest neighbors])
```

---

### C. Cluster-Based Indexes (`IndexIVFFlat`)
* **The Analogy**: A library organized by genres. If you are looking for a recipe, you immediately go to the *Cooking* shelf. You completely ignore *Sci-Fi*, *History*, and *Biographies*.
* **How it works**: Clusters vectors into $nlist$ regions (Voronoi cells). The search only compares the query with vectors belonging to the closest $nprobe$ clusters.
* **Block Diagram**:

```mermaid
flowchart TD
    Q([Query Vector Q]) --> Centroids{"Find closest centroids (e.g. Cooking shelf)"}
    Centroids -->|Search only this shelf| ClusterC["Cooking Shelf (Cluster 3)"]
    Centroids -.->|Ignore| ClusterA["Sci-Fi Shelf (Cluster 1)"]
    Centroids -.->|Ignore| ClusterB["History Shelf (Cluster 2)"]
    ClusterC --> Search["Local comparison of vectors in Cluster 3"]
    Search --> Results([Return approximate nearest neighbors])
```

---

### D. Quantized Indexes (`IndexIVFPQ` and `IndexIVFSQ8`)
* **The Analogy**: Converting high-fidelity music files (FLAC) into compressed MP3 format, or reducing a high-res photo to a 256-color palette. You shrink the file size by 4x to 32x. It doesn't look/sound 100% identical, but it is close enough to search/understand without running out of memory.
* **How it works**:
  * **Scalar Quantization (SQ8)**: Rounds 32-bit floats into 8-bit integers (reducing memory by 4x).
  * **Product Quantization (PQ)**: Splits vectors into subspaces and maps each subspace to a compact codebook index (reducing memory by 32x+).
* **Block Diagram**:

```mermaid
flowchart TD
    subgraph SQ8 ["Scalar Quantization (SQ8)"]
        direction LR
        Float["32-bit float value:<br>0.435792"] -->|Round to 8-bit range| Int["8-bit integer value:<br>111"]
    end
    
    subgraph PQ ["Product Quantization (PQ)"]
        direction TB
        Vector["High-dim Vector (d=768)"] --> Split["Split into M=16 sub-vectors"]
        Split --> Map["Match each sub-vector to codebook centroids"]
        Map --> Codes["Store 16 centroid indices (1 byte each)<br>Total = 16 bytes instead of 3072 bytes!"]
    end
```
