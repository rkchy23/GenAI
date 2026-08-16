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

# Session 3: Practical Vector Search with FAISS

**FAISS** (Facebook AI Research Similarity Search) is an open-source library written in C++ (with complete Python wrappers) designed to store, index, and query dense semantic vectors. It provides standard building blocks to construct local in-memory vector databases.

---

## The FAISS Processing Pipeline

The following diagram maps the lifecycle of document parsing, encoding, indexing, and querying using the FAISS library:

```mermaid
graph TD
    subgraph Raw_Data_Parsing ["1. Document Preprocessing"]
        HTML["HTML Documents Directory"] --> ReadFiles["Read HTML Files"]
        ReadFiles --> TextExtract["Extract Plain Text (BeautifulSoup)"]
    end

    subgraph Vector_Generation ["2. Sentence Embedding & Normalization"]
        TextExtract --> SBERT["Generate Embeddings (all-MiniLM-L6-v2)"]
        SBERT --> Float32["Convert to float32 NumPy Array"]
        Float32 --> L2Norm["L2 Normalize Vectors (for Cosine search)"]
    end

    subgraph FAISS_Indexing ["3. FAISS Index Construction"]
        L2Norm --> IndexHNSW["HNSW Index (IndexHNSWFlat + IndexIDMap2)"]
        L2Norm --> IndexIVF["IVF Index (IndexIVFFlat + IndexFlatIP + Train)"]
    end

    subgraph Search_Execution ["4. Query Phase"]
        QueryText(["Query: 'AI in simulations'"]) --> EmbedQuery["Embed & Normalize Query Vector"]
        EmbedQuery --> SearchIndices["Run index.search(q, K)"]
        IndexHNSW -.-> SearchIndices
        IndexIVF -.-> SearchIndices
        SearchIndices --> MapIDs["Map Int64 IDs back to Filenames"]
        MapIDs --> Print["Print Rank, Score & Filename"]
    end

    class Raw_Data_Parsing,Vector_Generation,FAISS_Indexing,Search_Execution defaultNode;
```

---

## 1. Document Extraction and Embedding Generation

Before loading vectors into FAISS, we parse raw HTML documents, extract clean text, generate vector embeddings, and construct deterministic int64 IDs.

```python
from pathlib import Path
from bs4 import BeautifulSoup
import numpy as np
from sentence_transformers import SentenceTransformer

# Path to the raw HTML files
HTML_DIR = Path(r"C:\Rajesh\Aprompt Engineering\RAG\Tutorial\RAG_3\html_documents")

# 1. Read files and extract text
file_paths = sorted(HTML_DIR.glob("*.html"))
texts = []
doc_ids = []
file_names = []

for fp in file_paths:
    html = fp.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(" ", strip=True)
    if not text:
        continue
    texts.append(text)
    doc_ids.append(fp.stem)
    file_names.append(fp.name)

# 2. Encode to embeddings using MiniLM (384-dimensional vector output)
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
emb = model.encode(texts, convert_to_numpy=True, normalize_embeddings=False).astype("float32")
emb = np.ascontiguousarray(emb)

N, d = emb.shape
print(f"Loaded {N} documents. Vector Dimension: {d}")

# 3. Create deterministic int64 IDs for FAISS Index mapping
ids_int64 = np.array([int(hash(s)) & 0x7FFFFFFF for s in doc_ids], dtype="int64")
```

---

## 2. Implementation: FAISS HNSW Index

To perform cosine similarity search with FAISS, we L2-normalize our vector embeddings. Cosine similarity then corresponds to the inner product of these normalized vectors.

```python
import faiss

# L2 normalize copy of embeddings for Cosine/IP mapping
emb_norm = emb.copy()
faiss.normalize_L2(emb_norm)

# Graph degree (connections per node)
M = 32

# Construct flat HNSW index
hnsw = faiss.IndexHNSWFlat(d, M)

# Configure HNSW tuning parameters
hnsw.hnsw.efConstruction = 200  # Accuracy trade-off during build
hnsw.hnsw.efSearch = 64          # Accuracy trade-off during query execution

# Wrap with IndexIDMap2 to preserve custom document IDs
hnsw_idmap = faiss.IndexIDMap2(hnsw)
hnsw_idmap.add_with_ids(emb_norm, ids_int64)

print(f"HNSW Index built with {hnsw_idmap.ntotal} vectors.")
```

### Search Query on HNSW

```python
query_text = "AI in simulations"

# Encode and normalize query vector
q = model.encode([query_text], convert_to_numpy=True, normalize_embeddings=False).astype("float32")
faiss.normalize_L2(q)

# Search
top_k = 5
D, I = hnsw_idmap.search(q, top_k)

# Map IDs back to filenames
id_to_file = {ids_int64[i]: file_names[i] for i in range(len(file_names))}

print("\nHNSW Search Results:")
for rank, (pid, score) in enumerate(zip(I[0].tolist(), D[0].tolist()), start=1):
    print(f"Rank {rank}: ID={pid} | Score={score:.4f} | File={id_to_file.get(pid)}")
```

---

## 3. Implementation: FAISS IVF Index

IVF indexes partition the space using centroid clustering. Unlike HNSW, **IVF indexes must be trained** (e.g. using $k$-means) on a sample of the data coordinates before inserting vectors.

```python
import faiss

# Normalize embeddings
emb_norm = emb.copy()
faiss.normalize_L2(emb_norm)

# Heuristic to determine centroid count (nlist) for small-to-medium datasets
nlist = min(64, max(8, len(ids_int64) // 5))

# Quantizer component (flat Inner Product metric)
quantizer = faiss.IndexFlatIP(d)

# IVF index configuration using Inner Product metric
ivf = faiss.IndexIVFFlat(quantizer, d, nlist, faiss.METRIC_INNER_PRODUCT)

# Train centroids using normalized vectors
ivf.train(emb_norm)

# Wrap with IDMap and insert document vectors
ivf_idmap = faiss.IndexIDMap2(ivf)
ivf_idmap.add_with_ids(emb_norm, ids_int64)

# Set probe width (how many clusters to scan on query)
ivf_idmap.nprobe = min(8, nlist)

print(f"IVF Index trained with {nlist} clusters. Total vectors: {ivf_idmap.ntotal}")
```

### Centroid (nlist) Tuning Guidelines
* **Heuristic Used**: `nlist = min(64, max(8, len(ids_int64) // 5))`
  * Ensures at least $8$ clusters to get benefits of partitioning.
  * Caps clusters at $64$ for small datasets to avoid empty or single-vector cells.
* **Large Scales**: For large datasets ($>100,000$ vectors), $nlist$ is typically scaled around $\sqrt{N}$ or fixed to common powers of two (e.g., $4096$, $8192$), and $nprobe$ is tuned incrementally to meet latency SLAs.

### Search Query on IVF

```python
# Encode and normalize query vector
q = model.encode([query_text], convert_to_numpy=True, normalize_embeddings=False).astype("float32")
faiss.normalize_L2(q)

# Configure search parameters dynamically if needed
ivf_idmap.nprobe = min(8, nlist)

# Search
D, I = ivf_idmap.search(q, top_k)

print("\nIVF Search Results:")
for rank, (pid, score) in enumerate(zip(I[0].tolist(), D[0].tolist()), start=1):
    print(f"Rank {rank}: ID={pid} | Score={score:.4f} | File={id_to_file.get(pid)}")
```
