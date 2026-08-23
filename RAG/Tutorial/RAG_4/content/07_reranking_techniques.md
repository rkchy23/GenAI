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

# Module 7: Reranking Techniques

## 1. Reranking Explained
Just because a document looks close in vector embedding space doesn’t guarantee it is the most contextually relevant or correct answer for a user query.

Think of it like dating apps:
* **Retrieval** is when you swipe through profiles and find a baseline group of matches that generally fit what you are looking for.
* **Reranking** is when you inspect those candidates very carefully to rank the best ones right at the top.

Since users rarely look beyond the first few results, we must ensure the top positions have the highest possible precision.

### 1.1 Retrieval vs. Reranking: Same Pipeline, Different Jobs

#### Retrieval (Stage 1)
* **Goal**: High recall, low latency. Sprint through millions of entries to fetch a baseline subset of candidates (e.g. top 100).
* **Methods**: Fast, pre-built vector structures (HNSW, IVF, ScaNN) or lexical posting lists (BM25).

#### Reranking (Stage 2)
* **Goal**: High precision. Order the retrieved candidate set so the most relevant items are placed at the absolute top.
* **Methods**: Rich, slower scoring metrics evaluated only on the subset (e.g., cross-encoders, exact term statistics, LLM-based re-scorers).

---

## 2. Reranking Families
With a candidate set in hand, we can apply different reranking strategies:
* **Lexical Rerankers (e.g. BM25)**: Fast and deterministic. Reward exact term overlaps to pull semantically similar but slightly off results back toward keyword correctness.
* **Neural Bi-Encoder Rerankers**: Still process queries and documents independently but are fine-tuned specifically to align vectors for rank precision.
* **Contextual Cross-Encoder Rerankers**: Process the query and candidate document together, allowing full self-attention across tokens. Excellent precision but higher latency/compute cost.

---

## 3. Local BM25 Reranking over FAISS Candidates
This script retrieves the top 100 documents using semantic search (FAISS) and then reranks them using a local BM25 scorer.

```python
import re
import math
import numpy as np

# -------- 0) Normalize embeddings once (for cosine similarity) --------
try:
    import faiss
    emb_norm = emb.copy().astype("float32")
    faiss.normalize_L2(emb_norm)
except Exception:
    emb_norm = (emb / np.linalg.norm(emb, axis=1, keepdims=True)).astype("float32")

# -------- 1) ID to Position Map --------
id_to_pos = {int(ids_int64[k]): k for k in range(len(ids_int64))}

# -------- 2) Tokenizer and BM25 Corpus Preparation --------
def tokenize(s: str):
    return re.findall(r"[a-z0-9]+", s.lower())

corpus_tokens = [tokenize(t) for t in texts]
doc_lens = np.array([len(toks) for toks in corpus_tokens], dtype=np.float32)
avgdl = float(doc_lens.mean()) if len(doc_lens) else 1.0

# Document frequency mapping
df = {}
for toks in corpus_tokens:
    for w in set(toks):
        df[w] = df.get(w, 0) + 1

N_docs = len(corpus_tokens)
k1, b = 1.2, 0.75 # Standard BM25 hyperparameters

def idf(w: str) -> float:
    n = df.get(w, 0)
    # Smooth to avoid negative / division by zero
    return math.log((N_docs - n + 0.5) / (n + 0.5) + 1.0)

def bm25_score(query_tokens, doc_idx: int) -> float:
    toks = corpus_tokens[doc_idx]
    if not toks:
        return 0.0
    dl = len(toks)
    norm = k1 * (1 - b + b * dl / avgdl)
    
    tf = {}
    for w in toks:
        tf[w] = tf.get(w, 0) + 1
        
    score = 0.0
    for w in query_tokens:
        f = tf.get(w)
        if not f:
            continue
        score += idf(w) * (f * (k1 + 1)) / (f + norm)
    return score

# -------- 3) Stage 1: ANN Semantic Retrieval --------
def ann_retrieve(query_text: str, top_k: int = 100):
    q = model.encode([query_text], convert_to_numpy=True, normalize_embeddings=False).astype("float32")
    try:
        import faiss
        qn = q.copy()
        faiss.normalize_L2(qn)
        D, I = hnsw_idmap.search(qn, top_k)
        raw_ids = [int(x) for x in I[0].tolist()]
        
        positions, scores = [], []
        for rid, sc in zip(raw_ids, D[0].tolist()):
            pos = id_to_pos.get(rid)
            if pos is not None:
                positions.append(pos)
                scores.append(sc)
        return positions, scores
    except Exception:
        # Fallback to NumPy cosine similarity
        qn = (q / np.linalg.norm(q, axis=1, keepdims=True)).astype("float32")
        sims = (emb_norm @ qn.T).ravel()
        positions = np.argsort(-sims)[:top_k].tolist()
        scores = [float(sims[i]) for i in positions]
        return positions, scores

# -------- 4) Stage 2: BM25 Lexical Rerank --------
def bm25_rerank(query_text: str, cand_positions, top_k_final: int = 10):
    qtoks = tokenize(query_text)
    scored = [(i, bm25_score(qtoks, i)) for i in cand_positions]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k_final]

# -------- 5) Before vs After Demo --------
def demo_bm25_rerank(query: str, ann_k: int = 100, final_k: int = 10, preview_chars: int = 120):
    cand_positions, vec_scores = ann_retrieve(query, top_k=ann_k)
    print(f"\nQuery: {query}")
    print("\nTop-5 by ANN (Stage 1 - Semantic):")
    for rank, (i, s) in enumerate(zip(cand_positions[:5], vec_scores[:5]), start=1):
        snippet = texts[i][:preview_chars].replace("\n", " ")
        print(f"{rank:>2}. id={doc_ids[i]} vec_sim={s:.4f} :: {snippet}...")
        
    reranked = bm25_rerank(query, cand_positions, top_k_final=final_k)
    print("\nTop-10 after BM25 Rerank (Stage 2 - Exact Term Boost):")
    for rank, (i, s) in enumerate(reranked, start=1):
        snippet = texts[i][:preview_chars].replace("\n", " ")
        print(f"{rank:>2}. id={doc_ids[i]} bm25={s:.4f} :: {snippet}...")

# Run test
demo_bm25_rerank("BM25 formula for lexical reranking in RAG")
```

### Note: Reranking vs. Hybrid Search
* **Hybrid Search** blends scores from sparse and dense spaces *during* the initial retrieval stage (merging two indices' candidate lists).
* **Reranking** runs a second-pass search using a more complex scoring model *after* initial retrieval has concluded on a small candidate set.

---

## 4. Managed Reranking with Pinecone (Cross-Encoder)
Pinecone provides a serverless inference endpoint to run state-of-the-art neural cross-encoder models for reranking.

```python
# REQUIRES: pip install -U "pinecone-client>=5.0.0"
from pinecone.grpc import PineconeGRPC as Pinecone

pc = Pinecone(api_key=api_key)
index = pc.Index("samplevectordb")
id_to_text = {str(doc_ids[i]): texts[i] for i in range(len(doc_ids))}

# 1. Retrieve raw candidates
def pinecone_retrieve(query_text: str, top_k: int = 25):
    qv = model.encode([query_text], convert_to_numpy=True, normalize_embeddings=False).astype("float32")[0].tolist()
    res = index.query(vector=qv, top_k=top_k, include_metadata=False)
    matches = res.get("matches", [])
    return [(m["id"], float(m["score"])) for m in matches if "id" in m]

# 2. Build doc payloads
def build_docs_for_rerank(candidates):
    docs = []
    for _id, _ in candidates:
        text = id_to_text.get(str(_id))
        if text:
            docs.append({"id": str(_id), "text": text})
    return docs

# 3. Request Pinecone Inference Reranker (BGE Reranker Model)
def pinecone_rerank(query_text: str, docs, top_n: int = 5, model_name: str = "bge-reranker-v2-m3"):
    rr = pc.inference.rerank(
        model=model_name,
        query=query_text,
        documents=docs,
        top_n=top_n,
        return_documents=True
    )
    
    out = []
    for item in rr.data:
        doc = item.get("document") if isinstance(item, dict) else item.document
        score = item.get("score") if isinstance(item, dict) else item.score
        out.append((doc["id"], float(score), doc["text"]))
    return out
```
