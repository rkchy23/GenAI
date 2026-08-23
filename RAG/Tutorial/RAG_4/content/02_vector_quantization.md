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

# Module 2: Vector Quantization

## 1. Concept of Vector Quantization
So far, we’ve been talking about dense indexes in FAISS — `IndexFlat`, `IVF`, `HNSW`, etc. Dense indexes store high-dimensional vectors (like 768 numbers for OpenAI embeddings or 384 numbers for Sentence Transformers) exactly as they are.

### The Scaling Problem
If you have 100 million vectors, each 768 float values, that’s:
$$\text{100,000,000} \times 768 \times 4 \text{ bytes} \approx 300\text{ GB}$$
That is huge — even before adding index graph/structure overhead. The more vectors you store, the more memory you need. When the index is too big for RAM, retrieval becomes slow or impossible.

That’s where **quantization** comes in. It’s like compressing your vectors without losing too much of the semantic meaning.

### The Core Idea of Vector Quantization
Mathematically, quantization is about approximating a continuous set of values with a limited set of representative values.

Think of your vectors as points in a very high-dimensional space. Each coordinate is a floating-point number — say `0.2345678`. Instead of storing that exact value, we store something close enough from a smaller, discrete set of possible numbers. This smaller set is called a **codebook**.

---

## 2. Product Quantization (PQ)
Directly building one huge codebook for all dimensions is computationally expensive. So Product Quantization (PQ) splits the vector into $M$ parts (sub-vectors), and each part is quantized separately. Each sub-vector has its own smaller codebook.

### 2.1 How it works
* **Step 1: Break the Vector Space into Chunks**  
  Imagine your vector $V$ is:
  $$V = [0.91, 0.43, 0.05, -0.34, 0.88, \dots] \quad (\text{dimension} = 768)$$
  We split this vector into smaller sub-vectors — for example, 8 numbers at a time. So now you have 96 small vectors instead of 1 big one.
* **Step 2: Create a Codebook for Each Chunk**  
  For each chunk, we run $k$-means clustering to find, say, 256 cluster centers (0–255, since $2^8 = 256$). These centers are like "representative patterns" for that subspace. Instead of storing the 8 real floats, we just store the index of the closest center (0 to 255). That means instead of $8 \times 4\text{ bytes} = 32\text{ bytes}$, we store just **1 byte**.
* **Step 3: Store Codes Instead of Full Floats**  
  After quantization, your 768-dimensional float vector becomes something like:
  $$[ 23, 118, 5, 201, \dots ] \quad (\text{each number is just 1 byte})$$
  This results in a compression ratio of **32x** or more!

### 2.2 Why It Works for ANN Search
When FAISS searches, it doesn’t need the exact vector for all candidates. It uses the compressed representation to narrow down potential matches, then (optionally) re-checks with the original vectors for the final top-$k$ results. You trade a little bit of accuracy for a huge gain in memory efficiency and speed.

> [!TIP]
> **Analogy to Remember**:  
> Think of your dense vector like a high-resolution photograph (exact floats). Quantization is like creating a color palette of 256 colors and storing only which color each pixel uses. The photo looks almost the same, but it’s way smaller in size. In FAISS terms, those 256 colors = the codebook.

---

## 3. Implementation in FAISS

### Option A: Standard Product Quantization (`IndexPQ`)
```python
import faiss
import numpy as np

# emb: (N, d) float32 array of your document vectors
N, d = emb.shape
m = 16       # number of sub-quantizers (d should be divisible by m)
nbits = 8    # bits per sub-quantizer (K=256 centroids per subspace)

# Initialize IndexPQ
index_pq = faiss.IndexPQ(d, m, nbits) # L2 metric by default

# If you want Inner Product / Cosine (on normalized vectors):
# faiss.normalize_L2(emb)
# index_pq = faiss.IndexPQ(d, m, nbits, faiss.METRIC_INNER_PRODUCT)

# Train on a sample (or the whole set if small)
train_size = min(50000, N)
faiss_idx = np.random.choice(N, train_size, replace=False)
index_pq.train(emb[faiss_idx])

# Add all vectors (compressed as PQ codes)
index_pq.add(emb)

# Query
q = emb[0:1] # or query embedding shaped (1, d)
D, I = index_pq.search(q, k=5)
print("Top-5 IDs:", I[0], "Approx distances:", D[0])
```

### Option B: IVF + Product Quantization (`IndexIVFPQ`)
```python
import faiss
import numpy as np

N, d = emb.shape
m = 16        # PQ sub-quantizers (d % m == 0)
nbits = 8     # bits per sub-quantizer (256 centroids)
nlist = 4096  # IVF clusters (tune by dataset size; ~sqrt(N) is a common rule)
nprobe = 16   # clusters to probe at query time (speed/recall knob)

quantizer = faiss.IndexFlatL2(d) # coarse quantizer
index_ivfpq = faiss.IndexIVFPQ(quantizer, d, nlist, m, nbits)

# Train IVF coarse centroids + PQ codebooks
train_size = min(100000, N)
faiss_idx = np.random.choice(N, train_size, replace=False)
index_ivfpq.train(emb[faiss_idx])

# Add all vectors (stored as PQ codes inside IVF lists)
index_ivfpq.add(emb)

# Set query-time breadth
index_ivfpq.nprobe = nprobe

# Query
q = emb[0:1]
D, I = index_ivfpq.search(q, k=5)
print("Top-5 IDs:", I[0], "Approx distances:", D[0])
```

---

## 4. Disadvantages of Vector Quantization
* **Accuracy loss (quantization error)**:  
  Distances are approximate; nearest neighbors can change compared to exact search. You can mitigate this by:
  * Increasing $m$ (more subspaces) or $nbits$ (larger sub-codebooks).
  * Probing more IVF lists ($nprobe$) if using IVF+PQ.
  * Re-ranking a small candidate set with exact vectors (if you store them on disk or load them elsewhere).
* **Parameter sensitivity**:  
  $M$ (sub-quantizers), $nbits$, $nlist$, and $nprobe$ need tuning per dataset. Poor choices lead to poor recall or wasted memory.
* **Training cost & distribution drift**:  
  Building codebooks requires $k$-means; it is non-trivial for very large datasets. If the data distribution shifts a lot later, codebooks become suboptimal (you may need to retrain).
* **Independence assumption between subspaces**:  
  PQ assumes subspaces are independent; strong cross-dimension correlations can hurt. 
  * *Mitigation*: OPQ (Optimized PQ) learns a rotation matrix before PQ to spread information more evenly across subspaces.
* **Limited arithmetic precision**:  
  With very small codebooks (e.g. 4 bits $\rightarrow$ 16 centroids), compression is great but approximation error grows.
* **Extra engineering for filtering/reranking**:  
  PQ indexes store compressed codes. If you need metadata filtering or exact re-ranking, you must keep sidecar metadata and possibly the original vectors for a final exact distance pass.
