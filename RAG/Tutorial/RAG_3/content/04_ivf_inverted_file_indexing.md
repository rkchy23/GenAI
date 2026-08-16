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

# Session 3: IVF (Inverted File Index)

While HNSW is highly efficient for datasets containing millions of vectors, it encounters bottlenecks at **extreme scale** (e.g., hundreds of millions or billions of records):
* **RAM Overhead**: Because HNSW stores explicit pointer lists for every node's edges across multiple layers, the indexing memory footprint expands significantly.
* **Sharding Limitations**: Graph topologies are difficult to partition cleanly across distributed machine clusters compared to bucketed database architectures.

To scale storage and query workloads under massive datasets, production systems implement the **Inverted File Index (IVF)** algorithm.

---

## 1. How IVF Works

Instead of searching the entire high-dimensional vector space, IVF partitions the coordinates into localized neighborhoods:

```mermaid
graph TD
    subgraph Space_Partitioning ["Vector Space Partitioning (Voronoi Cells)"]
        direction LR
        Cell1["Centroid 1 (Personal Loans)<br>• Vector 101<br>• Vector 102"]
        Cell2["Centroid 2 (Credit Cards)<br>• Vector 201<br>• Vector 202"]
        Cell3["Centroid 3 (Savings Accounts)<br>• Vector 301"]
    end

    subgraph Inverted_Lists ["Inverted File Index (IVF) Layout"]
        direction TB
        C1["Centroid 1"] ===> List1["Inverted List 1:<br>[Doc 101 ID, Doc 102 ID]"]
        C2["Centroid 2"] ===> List2["Inverted List 2:<br>[Doc 201 ID, Doc 202 ID]"]
        C3["Centroid 3"] ===> List3["Inverted List 3:<br>[Doc 301 ID]"]
    end

    class Space_Partitioning,Inverted_Lists defaultNode;
```

### The Index Building Phase:
1. **Centroid Training**: The database partitions the vector space into $nlist$ distinct regions using the $k$-means clustering algorithm. The center of each region is represented by a vector coordinate called a **centroid**.
2. **Inverted List Assignment**: Every vector in the dataset is compared to all centroids and assigned to the inverted list corresponding to its closest centroid.

---

## 2. IVF Query Execution Steps

When a user submits a query:
1. **Coarse Search**: The query vector $\mathbf{q}$ is compared to all $nlist$ centroids to identify the closest semantic clusters.
2. **Cluster Selection ($nprobe$)**: The query parameter $nprobe$ dictates how many centroid lists are searched. If $nprobe=3$, the retriever selects the three nearest centroids.
3. **Fine Search**: The database performs a detailed distance calculation (L2, Cosine) *only* against the vectors stored inside the selected centroid lists, returning the top-$k$ closest matches.

### Example Scenario
A user asks: *"What is the prepayment penalty for personal loans taken after April 2025?"*
* Suppose the database stores $800,000,000$ total vectors clustered into $nlist=1024$ centroids.
* During **Coarse Search**, the query vector is compared against the $1024$ centroids. It matches three closest centroids:
  * Centroid #217 (*"Personal loan policies"* list contains 1.2 million vectors).
  * Centroid #842 (*"Retail lending rules"* list contains 800,000 vectors).
  * Centroid #511 (*"General loan terms"* list contains 600,000 vectors).
* Setting $nprobe = 3$ limits the fine search to these three centroid lists, comparing the query against a pool of $2.6\text{ million}$ candidate vectors instead of the total $800\text{ million}$. This yields a **$300\times$ reduction in distance computations**.

---

## 3. Dynamic Vector Insertion

IVF handles new document vectors efficiently:
1. **Centroid Matching**: Pass the new vector through the centroid index to find its closest matching region.
2. **List Appending**: Append the vector details (ID, embedding float array, metadata) directly to the matched centroid's inverted list. This is a constant time $O(1)$ operation.
3. **Offline Maintenance**: Adding vectors does not affect the centroid coordinates in real-time. If the spatial data distribution shifts significantly over time, centroids are retrained offline to re-balance the cluster sizes.

---

## HNSW vs. IVF Index Comparison

| Feature | HNSW Index | IVF Index |
| :--- | :--- | :--- |
| **Memory Footprint** | **High** (stores edge arrays for all nodes). | **Low** (only stores centroid definitions and raw list mappings). |
| **Search Path** | Graph traversal hops across layers. | Coarse centroid mapping followed by local cluster scanning. |
| **Sharding Layout** | Complex to split graph topologies across servers. | Natural partitioning by centroid ID lists across clusters. |
| **Insertion Cost** | $O(\log N)$ traversal and edge restructuring. | $O(1)$ appending to the closest centroid list. |
| **Recall Optimization** | Adjusted at query time via $efSearch$. | Adjusted at query time via $nprobe$. |
