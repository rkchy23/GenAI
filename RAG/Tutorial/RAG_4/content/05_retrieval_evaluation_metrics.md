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

# Module 5: Retrieval Evaluation Metrics

## 1. Evaluating Retrieval from Vector Databases
Now that we know how to retrieve information from a vector database (using dense, sparse, or hybrid search), the next crucial question is: **How do we know if what we are retrieving is actually relevant?**

Think of a library search engine. We’ve organized the shelves and cataloged the books, and the staff is fetching items quickly… but are they bringing back the *correct* books? And are they bringing them back in the *correct order*?

### The Twist: Order Matters (Sometimes)
Classic evaluation metrics in classification tasks focus only on whether an item is correct or not:
* **Precision**: Of all the items fetched, how many are relevant?
* **Recall**: Of all the relevant items in the database, how many did we successfully fetch?

However, in search engines and RAG pipelines, **ordering** is critical. If a user searches for *"how to close a credit card"* and the top-ranked document is about *"credit card rewards"*, while the correct closure policy is buried at rank 15, the user experience will be poor even if the document is in the returned list.

Retrieval evaluation metrics are split into two major families:
* **Order-unaware metrics**: Care only about whether the relevant results appear within the top-$k$ returned set, not where exactly they are located.
* **Order-aware metrics**: Highly punish systems that put irrelevant results at the top and push relevant results down the list.

---

## 2. Order-Unaware Metrics

### A. Precision@K
* **Concept**: Of the $K$ results shown, what fraction were relevant?
* **Formula**:
  $$\text{Precision@K} = \frac{\text{Number of relevant items in top-}K}{K}$$
* **Example**: If the top-5 search results contain 3 relevant documents, then:
  $$\text{Precision@5} = \frac{3}{5} = 0.60$$

### B. Recall@K
* **Concept**: Of all the relevant documents in the entire corpus, what fraction did we manage to return in the top-$K$?
* **Formula**:
  $$\text{Recall@K} = \frac{\text{Number of relevant items in top-}K}{\text{Total relevant items in corpus}}$$
* **Example**: If there are 8 relevant documents in the database, and 3 of them are retrieved in our top-5 results, then:
  $$\text{Recall@5} = \frac{3}{8} = 0.375$$

---

## 3. Order-Aware Metrics

### A. Mean Reciprocal Rank (MRR@K)
* **Concept**: Evaluates where the **first** relevant document appears. If the first relevant document is at rank $r$, the query receives a score of $\frac{1}{r}$. If no relevant document is found in the top-$K$, the score is $0$.
* **Formula**:
  $$\text{MRR@K} = \frac{1}{|Q|} \sum_{q \in Q} \frac{1}{r_q}$$
  where $r_q$ is the rank of the first relevant document for query $q$.
* **Example**: For a single query, if the first relevant hit lands at rank 1, the score is $1.0$. If it lands at rank 5, the score is $0.2$.

### B. Mean Average Precision (MAP@K)
* **Concept**: Rewards systems that put multiple relevant documents near the top of the list. It computes the **Average Precision (AP)** for each query and averages them.
* **Formula**:
  $$\text{AP@K} = \frac{1}{\text{Total Relevant Docs}} \sum_{i=1}^{K} \text{Precision@i} \cdot \mathbb{I}(\text{doc}_i \text{ is relevant})$$

### C. Normalized Discounted Cumulative Gain (NDCG@K)
* **Concept**: Evaluates relevance based on position and supports **graded relevance** (e.g., highly relevant = 3, somewhat relevant = 1, irrelevant = 0). It discounts the value of a result logarithmically as its rank increases.
* **Discounted Cumulative Gain (DCG)**:
  $$\text{DCG@K} = \sum_{i=1}^{K} \frac{G_i}{\log_2(i + 1)}$$
* **NDCG**:
  $$\text{NDCG@K} = \frac{\text{DCG@K}}{\text{IDCG@K}}$$
  where **IDCG** (Ideal DCG) is the DCG of the best possible ordering of those results.

---

## 4. Python Implementation of Metrics
```python
import math

def precision_at_k(ranked_ids, relevant_ids, k):
    topk = ranked_ids[:k]
    hits = sum(1 for x in topk if x in relevant_ids)
    return hits / max(1, k)

def recall_at_k(ranked_ids, relevant_ids, k):
    if not relevant_ids:
        return 0.0
    topk = ranked_ids[:k]
    hits = sum(1 for x in topk if x in relevant_ids)
    return hits / len(relevant_ids)

def mrr_at_k(ranked_ids, relevant_ids, k):
    topk = ranked_ids[:k]
    for i, x in enumerate(topk, start=1):
        if x in relevant_ids:
            return 1.0 / i
    return 0.0

def average_precision_at_k(ranked_ids, relevant_ids, k):
    if not relevant_ids:
        return 0.0
    hits, ap = 0, 0.0
    for i, x in enumerate(ranked_ids[:k], start=1):
        if x in relevant_ids:
            hits += 1
            ap += hits / i
    return ap / len(relevant_ids)

def dcg_at_k(ranked_ids, gains_dict, k):
    # gains_dict: dict mapping doc_id -> relevance grade (e.g., 0, 1, 2, 3)
    dcg = 0.0
    for i, x in enumerate(ranked_ids[:k], start=1):
        g = gains_dict.get(x, 0.0)
        dcg += g / math.log2(i + 1)
    return dcg

def ndcg_at_k(ranked_ids, gains_dict, k):
    dcg = dcg_at_k(ranked_ids, gains_dict, k)
    # Sort docs by relevance grade descending to build ideal list
    ideal = sorted(gains_dict.items(), key=lambda kv: kv[1], reverse=True)
    ideal_ids = [doc_id for doc_id, g in ideal]
    idcg = dcg_at_k(ideal_ids, gains_dict, k)
    return 0.0 if idcg == 0.0 else dcg / idcg
```
