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

# Session 2: Retrieval-Side Search Strategies

Once corporate documents are chunked and stored as embeddings, the RAG pipeline must search the database. This is the **retrieval-side strategy**—refining how matches are scored, filtered, and sorted before presenting context to the LLM.

---

## 1. Similarity Metrics

When searching a vector space, we compare the query vector $\mathbf{q}$ and a document vector $\mathbf{d}$. There are three standard metrics to measure their relationship:

### Cosine Similarity
Measures the cosine of the angle between the two vectors, ignoring vector lengths. It focuses purely on direction (semantic topic similarity).
$$\text{Cosine Similarity}(\mathbf{q}, \mathbf{d}) = \frac{\mathbf{q} \cdot \mathbf{d}}{\|\mathbf{q}\| \|\mathbf{d}\|}$$

### Dot Product
Calculates the algebraic product of coordinate entries. It is sensitive to both direction and vector magnitudes (word frequencies/length).
$$\text{Dot Product}(\mathbf{q}, \mathbf{d}) = \mathbf{q} \cdot \mathbf{d} = \sum_{i=1}^{n} q_i d_i$$

### Euclidean Distance
Measures the straight-line distance between the two coordinates. A smaller distance indicates higher similarity.
$$\text{Euclidean Distance}(\mathbf{q}, \mathbf{d}) = \sqrt{\sum_{i=1}^{n} (q_i - d_i)^2}$$

---

## 2. Similarity Score Thresholding

A naive retriever always returns the top-$k$ document segments, even if their similarity scores are very low. This introduces irrelevant noise into the LLM's prompt.

By setting a **Similarity Score Threshold** (e.g., $0.55$), we establish a quality floor:
* Chunks with similarity $\ge 0.55$ are passed to the generator.
* Chunks with similarity $< 0.55$ are ignored as unrelated.

```text
Query: "How soon can I renew my loan?"
--------------------------------------------------------------
* Chunk A [Score: 0.83]: "Loans can be renewed after 6 months." ➔ (PASSED)
* Chunk B [Score: 0.44]: "Our branches in Delhi open at 9 AM." ➔ (FILTERED OUT)
```

### When to Use
* In high-stakes domains (legal compliance, finance) where precision is mandatory.
* When data sources are noisy, broad, or cover disparate themes.

---

## 3. Maximum Marginal Relevance (MMR)

If you perform a standard similarity search (Vanilla Top-K), the returned chunks are often highly redundant (e.g., three chunks expressing the same clause in slightly different words). The LLM is forced to read repetitive facts, leaving less room in its context window for other important details.

**Maximum Marginal Relevance (MMR)** balances query relevance with information diversity:

```mermaid
graph TD
    Query([User Query]) --> Match[Similarity Scorer]
    Match --> Chunks[Candidate Chunk Pool]
    
    subgraph MMR ["Maximum Marginal Relevance (MMR) Selection Loop"]
        direction TB
        C1["Pick Chunk 1 (Highest Similarity)"] --> Loop
        Loop["Evaluate Remaining Chunks"] -->|Calculate Relevance to Query| Score
        Loop -->|Calculate Dissimilarity to Selected Chunks| Diversity
        Score & Diversity -->|"Weighted Balance (λ)"| MMR_Formula["MMR Score = λ * Sim(q, c) - (1-λ) * Max(Sim(c, s))"]
        MMR_Formula -->|"Select Highest Score"| Selected["Add to Selected List"]
        Selected -->|"If list length < K"| Loop
    end

    class MMR,MMR_Formula defaultNode;
```

The scoring formula is:
$$\text{MMR}(q, C, S) = \arg\max_{c \in C \setminus S} \left[ \lambda \cdot \text{Sim}_1(c, q) - (1 - \lambda) \cdot \max_{s \in S} \text{Sim}_2(c, s) \right]$$

Where:
* $q$ is the query.
* $C$ is the set of all candidate retrieved chunks.
* $S$ is the set of already selected chunks.
* $\lambda \in [0, 1]$ is a tuning parameter. $\lambda = 1$ is pure relevance; $\lambda = 0$ is pure diversity.

### Python Code: Vanilla vs. MMR

```python
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Sample policy chunks
chunks = [
    "Applicants must be at least 21 years old.",
    "Minimum monthly salary is ₹25,000.",
    "Applicants must have a credit score above 700.",
    "Applicants must be at least 21 years old and earn ₹25,000.",
    "Minimum credit score of 700 is required.",
    "Personal loans are not available to self-employed applicants.",
    "EMI defaults attract a penalty of 2% per month."
]

query = "What are the age, salary, and credit score requirements for a personal loan?"

# Vectorize
model = SentenceTransformer('all-MiniLM-L6-v2')
chunk_embeddings = model.encode(chunks)
query_embedding = model.encode([query])[0]

# --- 1. Vanilla Top-K ---
def vanilla_top_k(chunk_embeddings, query_embedding, k=3):
    similarities = cosine_similarity([query_embedding], chunk_embeddings)[0]
    top_k_idx = similarities.argsort()[-k:][::-1]
    return [chunks[i] for i in top_k_idx], similarities[top_k_idx]

# --- 2. MMR ---
def mmr(chunk_embeddings, query_embedding, k=3, lambda_param=0.7):
    similarities = cosine_similarity(chunk_embeddings, [query_embedding]).flatten()
    selected_idx = []
    candidate_idx = list(range(len(chunks)))

    for _ in range(k):
        if not selected_idx:
            idx = np.argmax(similarities)
            selected_idx.append(idx)
            candidate_idx.remove(idx)
            continue
        
        diversity = np.array([
            max(cosine_similarity([chunk_embeddings[i]], [chunk_embeddings[j]])[0][0] for j in selected_idx)
            for i in candidate_idx
        ])
        
        mmr_scores = lambda_param * similarities[candidate_idx] - (1 - lambda_param) * diversity
        idx = candidate_idx[np.argmax(mmr_scores)]
        selected_idx.append(idx)
        candidate_idx.remove(idx)
        
    return [chunks[i] for i in selected_idx]

# Display Results
v_res, v_scores = vanilla_top_k(chunk_embeddings, query_embedding, k=3)
mmr_res = mmr(chunk_embeddings, query_embedding, k=3, lambda_param=0.7)

print("Vanilla Top-3 (Contains redundancy, misses salary):")
for text, s in zip(v_res, v_scores):
    print(f"  - {text} [Score: {s:.2f}]")

print("\nMMR Top-3 (Diverse: covers age, salary, and score):")
for text in mmr_res:
    print(f"  - {text}")
```

---

## 4. Metadata Filtering & Re-ranking

A purely semantic search does not know the difference between an old document, a draft, and an official active policy. It matches text based on vocabulary overlap.

To make search context-aware, we apply **Metadata Filtering & Re-ranking**:

```mermaid
graph LR
    subgraph Raw_Search ["Vector Database Search"]
        q([Query]) --> VSearch[Similarity Search]
        VSearch --> Candidates["Unsorted Chunks<br>(May contain drafts / legacy text)"]
    end

    subgraph Metadata_Rerank ["Metadata Filtering & Re-ranking"]
        Candidates --> MetaFilter{"Filter out drafts?"}
        MetaFilter -->|Yes| Filtered["Active Policy Chunks"]
        Filtered --> RecencySort["Sort by Recency (Newest First)"]
    end

    RecencySort --> Final["Grounded Context Chunks<br>(Current & Verified)"]

    class Raw_Search,Metadata_Rerank defaultNode;
```

### Example Scenario
A user asks: *"What is the minimum salary for a loan?"*
* **Chunk A (2018 Policy)**: Minimum salary is ₹20,000.
* **Chunk B (2024 Policy)**: Minimum salary is ₹25,000.
* **Chunk C (2025 Draft)**: Draft proposal to raise minimum to ₹28,000.

Without filtering, the retriever might return the 2018 policy due to semantic overlap. With metadata re-ranking, we filter out draft labels and sort by publication year descending, ensuring the LLM answers using the correct 2024 policy.

### Python Code: Recency Re-ranking

```python
chunks_metadata = [
    {"text": "Applicants must be at least 21 years old.", "year": 2018, "type": "policy"},
    {"text": "Minimum monthly salary is ₹25,000.", "year": 2024, "type": "policy"},
    {"text": "Applicants must have a credit score above 700.", "year": 2024, "type": "policy"},
    {"text": "Applicants must be at least 21 years old and earn ₹25,000.", "year": 2019, "type": "policy"},
    {"text": "Minimum credit score of 700 is required.", "year": 2018, "type": "faq"},
    {"text": "Personal loans are not available to self-employed applicants.", "year": 2023, "type": "faq"}
]

chunks = [item["text"] for item in chunks_metadata]
model = SentenceTransformer('all-MiniLM-L6-v2')
chunk_embeddings = model.encode(chunks)
query_embedding = model.encode(["What are the age and salary requirements?"])[0]

# Retrieve candidate indices
def retrieve_candidates(embeddings, query_emb, k=3):
    sims = cosine_similarity([query_emb], embeddings)[0]
    return sims.argsort()[-k:][::-1]

candidate_indices = retrieve_candidates(chunk_embeddings, query_embedding, k=3)

# Re-rank by year (Newest first)
def rerank_by_recency(indices, metadata):
    # Sort indices by metadata 'year' value descending
    sorted_indices = sorted(indices, key=lambda idx: metadata[idx]["year"], reverse=True)
    return [metadata[idx]["text"] for idx in sorted_indices]

reranked_results = rerank_by_recency(candidate_indices, chunks_metadata)
print("Re-ranked results (Newest first):")
for text in reranked_results:
    print(f"  - {text}")
```
