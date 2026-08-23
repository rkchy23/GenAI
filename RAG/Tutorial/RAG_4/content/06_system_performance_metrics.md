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

# Module 6: System Performance Metrics

## 1. QPS & Latency
While retrieval evaluation metrics (like Recall@K or NDCG) tell us if the database returns the *correct* results, system performance metrics tell us if the database can serve real users in real time.

In production environments, we focus on two primary performance vectors:
* **Throughput (QPS)**: Queries per Second.
* **Latency**: The time between sending a query and receiving the response.

### A. What QPS Really Measures
Queries per Second (QPS) is the number of search queries the system finishes per wall-clock second over a specific measurement window. QPS is not a static number — it depends heavily on:
* Hardware (CPU cores, memory, SSD speeds, GPU).
* Index structure (HNSW degree $M$, list count $nlist$, etc.).
* Query complexity and search breadth parameters (e.g. $efSearch$ in HNSW).
* Batching sizes and degree of search concurrency.

### B. Why QPS Alone is Not Enough (The Tail Latency Trap)
If you only look at throughput or average latency, you might miss issues that cause severe delays for some users. For example, a system with a high average QPS could still have a small percentage of queries that take longer than 1 second to complete.

In real systems, the user experience is dictated by the slowest queries they encounter, not the average.

### C. Latency and Percentiles
We measure latency in milliseconds (ms) and analyze it using percentiles:
* **p50 Latency (Median)**: 50% of queries finish in this time or less. Represents the typical user experience.
* **p95 Latency**: 95% of queries finish in this time or less; 5% are slower. Captures tail behavior for a small minority of requests.
* **p99 Latency**: 99% of queries finish in this time or less; 1% are slower. Captures the extreme tail latency. This is crucial for SLA compliance and system stability.

| Metric | Value |
| :--- | :--- |
| **QPS** | 150,000 |
| **p50 Latency** | 5 ms |
| **p95 Latency** | 50 ms |
| **p99 Latency** | 1,200 ms |

In this scenario, despite excellent QPS and typical latency (5 ms), the slowest 1% of queries take over 1.2 seconds, which can cause timeouts at the front-end or API gateways.

---

## 2. Measuring QPS and Latency in FAISS (HNSW)

### Experimental Setup
We evaluate a `FAISS HNSW` index using `MiniLM` embeddings.
* SentenceTransformer: `all-MiniLM-L6-v2`.
* Cosine similarity via L2 normalization and Inner Product (IP) metric.
* HNSW configurations: $M = 32$, $efConstruction = 200$, $efSearch = 64$.
* Wrapped with `IndexIDMap2` to preserve custom IDs.

### Benchmarking Code
```python
import time
import numpy as np
from concurrent.futures import ThreadPoolExecutor, as_completed
import faiss

# --- 0) Build a realistic query set (replicated to target 2000 queries) ---
query_texts = [
    "AI in simulations",
    "reinforcement learning in finance",
    "vector database indexing strategies",
    "knowledge graph for RAG",
    "approximate nearest neighbors for retrieval",
    "semantic search over HTML documents",
    "short text queries vs paragraph queries",
    "hybrid sparse-dense retrieval for FAQs",
    "document reranking with cross-encoders",
    "system design for multi-tenant retrieval"
] * 200 
top_k = 10

# --- 1) Encode and normalize queries once up front ---
# We measure the database search latency, not the model embedding latency.
q_mat = model.encode(
    query_texts,
    convert_to_numpy=True,
    normalize_embeddings=False
).astype("float32")
faiss.normalize_L2(q_mat)
print("Encoded queries matrix shape:", q_mat.shape)

# --- 2) Warm-up phase ---
def run_search(qv):
    return hnsw_idmap.search(qv.reshape(1, -1), top_k)
for i in range(min(50, len(q_mat))):
    run_search(q_mat[i])

# --- 3) Single-thread measurement (Baseline) ---
def measure_single_thread(q_vectors):
    lat_ms = []
    start = time.perf_counter()
    for qv in q_vectors:
        t0 = time.perf_counter()
        _ = hnsw_idmap.search(qv.reshape(1, -1), top_k)
        t1 = time.perf_counter()
        lat_ms.append((t1 - t0) * 1000.0)
    total_time = time.perf_counter() - start
    qps = len(q_vectors) / total_time if total_time > 0 else float("inf")
    lat_ms = np.array(lat_ms, dtype=np.float64)
    return {
        "mode": "single-thread",
        "total_queries": len(q_vectors),
        "total_time_s": total_time,
        "qps": qps,
        "p50_ms": float(np.percentile(lat_ms, 50)),
        "p95_ms": float(np.percentile(lat_ms, 95)),
        "p99_ms": float(np.percentile(lat_ms, 99)),
    }

single_stats = measure_single_thread(q_mat)
print("\n[Single-thread]")
for k, v in single_stats.items():
    print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")

# --- 4) Concurrent measurement (Thread Pool + Batching) ---
def measure_concurrent(q_vectors, max_workers=8, batch_size=8):
    batches = []
    for i in range(0, len(q_vectors), batch_size):
        batches.append(q_vectors[i:i+batch_size])
    lat_ms = []
    start = time.perf_counter()
    
    def task(batch):
        t0 = time.perf_counter()
        D, I = hnsw_idmap.search(batch, top_k) # matrix search
        t1 = time.perf_counter()
        per_query_ms = ((t1 - t0) * 1000.0) / len(batch)
        return per_query_ms, len(batch)
        
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futures = [ex.submit(task, b) for b in batches]
        total_queries = 0
        for fut in as_completed(futures):
            per_q_ms, n = fut.result()
            total_queries += n
            lat_ms.extend([per_q_ms] * n)
            
    total_time = time.perf_counter() - start
    qps = len(q_vectors) / total_time if total_time > 0 else float("inf")
    lat_ms = np.array(lat_ms, dtype=np.float64)
    return {
        "mode": "concurrent",
        "max_workers": max_workers,
        "batch_size": batch_size,
        "total_queries": len(q_vectors),
        "total_time_s": total_time,
        "qps": qps,
        "p50_ms": float(np.percentile(lat_ms, 50)),
        "p95_ms": float(np.percentile(lat_ms, 95)),
        "p99_ms": float(np.percentile(lat_ms, 99)),
    }

# Run a small grid search of configurations
for workers in [4, 8, 16]:
    for bsz in [1, 8, 32]:
        stats = measure_concurrent(q_mat, max_workers=workers, batch_size=bsz)
        print(f"\n[Concurrent] workers={workers}, batch_size={bsz}")
        for k, v in stats.items():
            print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")
```

### Understanding the Results
* **Single Thread Baseline**: Typically gets very high QPS (e.g. ~18.8k) and ultra-low latency (p50 ~ 0.05ms) because all search memory is local to the thread, fitting in the CPU cache.
* **Low Concurrency & Single-Batch (Workers = 4, Batch Size = 1)**: Often shows a **drop** in QPS compared to the single-thread run. This is due to Python's Global Interpreter Lock (GIL) contention and threading scheduling overhead, which outweigh the benefits of parallel search for ultra-fast in-memory queries.
* **High Concurrency & High Batch Size (Workers = 8, Batch Size = 32)**: Often yields the highest performance (e.g. ~175k QPS) because FAISS leverages BLAS libraries for parallel matrix operations inside the C++ layer, bypassing GIL issues.

---

## 3. Build Time, Memory, and disk I/O Metrics

### A. Index Build Time
Build time is the wall-clock time required to construct the index graph structures. This affects how frequently you can rebuild or update your database index. HNSW parameters $M$ and $efConstruction$ determine this build-time cost.

```python
import time
import faiss
import numpy as np

def build_hnsw_idmap_timed(emb_norm: np.ndarray, ids_int64: np.ndarray, M: int = 32, efc: int = 200, use_ip_metric: bool = True):
    N, d = emb_norm.shape
    metric = faiss.METRIC_INNER_PRODUCT if use_ip_metric else faiss.METRIC_L2
    
    try:
        base = faiss.IndexHNSWFlat(d, M, metric)
    except TypeError:
        base = faiss.IndexHNSWFlat(d, M)
        
    base.hnsw.efConstruction = int(efc)
    index = faiss.IndexIDMap2(base)
    
    t0 = time.perf_counter()
    index.add_with_ids(emb_norm, ids_int64)
    t1 = time.perf_counter()
    
    stats = {
        "N": int(N),
        "dim": int(d),
        "M": int(M),
        "efConstruction": int(efc),
        "build_time_s": t1 - t0,
        "add_rate_vectors_per_s": float(N / (t1 - t0)) if (t1 - t0) > 0 else float("inf")
    }
    return index, stats
```

### B. Memory Utilization (RAM)
Memory utilization measures the system Resident Set Size (RSS) allocated to the process after building the index.
* **Why it matters**: Determines whether your index can fit in RAM on a single serving node.
* **Note**: Standard Python size checks (e.g. `sys.getsizeof`) do not capture native allocations made inside FAISS's C++ components; we must check process RSS using `psutil`.

```python
import os, psutil, time

def rss_mb():
    return psutil.Process(os.getpid()).memory_info().rss / (1024**2)

def measure_memory_hnsw_idmap(emb_norm: np.ndarray, ids_int64: np.ndarray, M: int = 32, efc: int = 200, use_ip_metric: bool = True):
    N, d = emb_norm.shape
    metric = faiss.METRIC_INNER_PRODUCT if use_ip_metric else faiss.METRIC_L2
    
    try:
        base = faiss.IndexHNSWFlat(d, M, metric)
    except TypeError:
        base = faiss.IndexHNSWFlat(d, M)
    base.hnsw.efConstruction = int(efc)
    index = faiss.IndexIDMap2(base)
    
    before = rss_mb()
    t0 = time.perf_counter()
    index.add_with_ids(emb_norm, ids_int64)
    t1 = time.perf_counter()
    after = rss_mb()
    
    vector_mb_est = (N * d * 4) / (1024**2) # float32 = 4 bytes
    stats = {
        "N": int(N),
        "dim": int(d),
        "M": int(M),
        "efConstruction": int(efc),
        "rss_before_mb": before,
        "rss_after_mb": after,
        "index_increment_mb": after - before,
        "vector_payload_mb_est": vector_mb_est,
        "graph_overhead_mb_est": (after - before) - vector_mb_est,
    }
    return index, stats
```

### C. Disk I/O (Save/Load)
Disk I/O measures the final serialized size of the index and the time required to write and read it to/from storage. This controls container rollout and cold-start latencies.

```python
import os, time

SAVE_PATH = "hnsw_idmap.index"

def write_index_timed(index, path=SAVE_PATH):
    t0 = time.perf_counter()
    faiss.write_index(index, path)
    t1 = time.perf_counter()
    size_mb = os.path.getsize(path) / (1024**2)
    return {
        "file": path,
        "size_mb": size_mb,
        "write_time_s": t1 - t0,
        "write_throughput_mb_s": size_mb / (t1 - t0) if (t1 - t0) > 0 else float("inf"),
    }

def read_index_timed(path=SAVE_PATH):
    t0 = time.perf_counter()
    idx = faiss.read_index(path)
    t1 = time.perf_counter()
    size_mb = os.path.getsize(path) / (1024**2)
    return idx, {
        "file": path,
        "size_mb": size_mb,
        "read_time_s": t1 - t0,
        "read_throughput_mb_s": size_mb / (t1 - t0) if (t1 - t0) > 0 else float("inf"),
    }
```
