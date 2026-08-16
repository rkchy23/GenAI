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

# Session 3: HNSW (Hierarchical Navigable Small World)

The **HNSW** index structure is one of the most widely used Approximate Nearest Neighbor (ANN) algorithms in production vector databases (such as Pinecone, Weaviate, and Qdrant). It is designed to navigate high-dimensional vector spaces in sub-linear time.

---

## 1. The Small World Principle

HNSW draws inspiration from graph theory and social network dynamics:
* **The Concept**: In a "Small World" network, even if vertices are not directly connected, they can reach each other in a small number of hops. This is similar to the "six degrees of separation" rule in human networks.
* **Graph Elements**:
  * **Nodes**: Represent stored document chunk vectors.
  * **Edges**: Represent bidirectional links between nearest neighbor vectors.
  * **Shortcuts**: The index constructs a set of long-range edges that allow traversal queries to skip across large volumes of data points in a single step.

---

## 2. The Hierarchical Layering

Instead of navigating a single flat graph (which becomes slow on large datasets), HNSW distributes nodes across multiple layers, behaving like a road system:

```mermaid
graph TD
    subgraph HNSW_Layers ["HNSW Multi-Layer Graph Architecture"]
        direction TB
        
        subgraph Layer3 ["Layer 3 (Express Highways - Top Layer)"]
            L3_A["Node A"] --- L3_D["Node D"]
        end

        subgraph Layer2 ["Layer 2 (State Routes - Sparse)"]
            L2_A["Node A"] --- L2_D["Node D"]
            L2_D --- L2_F["Node F"]
        end

        subgraph Layer1 ["Layer 1 (Local Roads - Mid Density)"]
            L1_A["Node A"] --- L1_C["Node C"]
            L1_C --- L1_D["Node D"]
            L1_D --- L1_F["Node F"]
            L1_F --- L1_H["Node H"]
        end

        subgraph Layer0 ["Layer 0 (City Streets - Dense Base Network)"]
            L0_A["Node A"] --- L0_B["Node B"]
            L0_B --- L0_C["Node C"]
            L0_C --- L0_D["Node D"]
            L0_D --- L0_E["Node E"]
            L0_E --- L0_F["Node F"]
            L0_F --- L0_G["Node G"]
            L0_G --- L0_H["Node H"]
        end
    end

    class HNSW_Layers,Layer3,Layer2,Layer1,Layer0 defaultNode;
```

* **Top Layers (Sparse)**: Contain very few nodes connected by long-range shortcut edges. Queries traverse these layers to make large spatial jumps.
* **Bottom Layer (Dense - Layer 0)**: Contains every single vector in the index. Traversal here performs local search to resolve exact neighbors.

---

## 3. Search Traversal Walkthrough

```mermaid
flowchart TD
    Start([Query Vector Q]) -->|1. Start at Top Layer Entry Point| CurrentNode[Current Node = Entry Node]
    CurrentNode --> EvaluateNeighbors{"Evaluate Neighbors"}
    EvaluateNeighbors -->|Compute Cosine Distance| FindClosest["Find closest neighbor N"]
    FindClosest --> CheckCloser{"Is N closer to Q than Current Node?"}
    CheckCloser -->|Yes| Hop["Hop to N (Current Node = N)"] --> EvaluateNeighbors
    CheckCloser -->|No| CheckBottom{"Are we at Layer 0 (Bottom)?"}
    CheckBottom -->|No| DropLayer["Drop down to next lower Layer"] --> EvaluateNeighbors
    CheckBottom -->|Yes| LocalSearch["Perform local search of M0 neighbors"] --> Return["Return Top-K results"]
```

### Scenario
You have indexed $10,000$ support manuals using HNSW. A user submits the query: *"How can I pay off my personal loan early without extra fees?"*

1. **Query Vectorization**: The query text is encoded into vector $\mathbf{q}$.
2. **Top Layer Navigation**: The search starts at the entry point node on the top layer (Layer 3). Suppose it checks Node A (about *"EMI schedules"*) and Node C (about *"loan preclosure"*). Since $\mathbf{q}$ is closer to Node C, the search hops to Node C.
3. **Descending Layers**: When no neighbor on Layer 3 is closer to $\mathbf{q}$ than Node C, the algorithm drops to Node C's counterpart on Layer 2. It scans local neighbors on Layer 2 (e.g., *"Gold loan repayment"* and *"foreclosure penalties"*), hopping to the closest candidate.
4. **Bottom Layer Refinement**: This drop-and-hop loop repeats until the search reaches the dense Layer 0. It executes a local neighborhood search around the final point to retrieve the top-$k$ closest entries:
   * *"Policy on pre-closing a personal loan without penalty"* (Highest similarity match).
   * *"Procedure for prepaying your personal loan"*.

---

## 4. Document Ingestion and Graph Construction

HNSW is an **online** index: you insert document vectors one by one without needing to rebuild the entire graph.

### The Promotion Probability
When a new vector is inserted, the index draws a random maximum layer level $L$ for it using an exponential decay distribution.
* Most vectors get $L = 0$, meaning they only exist on the bottom layer.
* A small fraction get $L = 1$.
* An even smaller fraction get $L = 2$, and so on.

### The Insertion Steps:
1. **Descent**: Start at the top layer entry point and perform a greedy descent down to layer $L+1$ to find the closest entry node near the insertion point.
2. **Wiring (Layers $L$ down to $0$)**:
   * **Candidate Search**: At each layer where the new node lives, run a best-first beam search (using width $efConstruction$) to gather candidates.
   * **Neighbor Selection Heuristic**: Out of the candidates, select up to $M$ neighbors (or $M_0$ on Layer 0) to connect to. The heuristic does not just select the nearest points by distance; it chooses points that spread out in different directions (diversification) to prevent clumping.
   * **Bidirectional Linking**: Establish links from the new node to the chosen neighbors, and add back-links from the neighbors to the new node (pruning their existing links if they exceed their degree limits).
3. **Entry Point Update**: If the random draw $L$ is higher than the current maximum layer in the index, the top layer increases, and the new vector becomes the entry point for future operations.

---

## 5. HNSW Hyperparameters

To balance build speed, memory consumption, and query accuracy, developers tune three parameters:

### $M$ (Graph Degree)
* **What it is**: The maximum number of bidirectional connections (edges) each node can store on upper layers. On Layer 0, the cap is $M_0 \approx 2 \times M$.
* **Trade-off**:
  * **Larger $M$**: Denser graph, richer paths, higher search recall, but uses significantly more memory.
  * **Smaller $M$**: Sparser graph, faster builds, lower memory footprint, but the graph can become "stringy", reducing recall.
  * *Typical Range*: $16$ to $64$.

### $efConstruction$ (Build-Time Search Breadth)
* **What it is**: The number of candidate neighbors evaluated during node insertion.
* **Trade-off**:
  * **Larger $efConstruction$**: More thorough neighbor search during build, yielding better graph navigation paths and higher recall, but increases build time.
  * *Typical Range*: $64$ to $200$.

### $efSearch$ (Query-Time Search Breadth)
* **What it is**: The size of the candidate list evaluated during search traversal.
* **Trade-off**:
  * **Larger $efSearch$**: Higher query accuracy (closer to exact search), but increases search latency.
  * *Rule of Thumb*: Often set to $5\times$ to $10\times$ the requested top-$k$ limit (e.g., if top-$k=10$, set $efSearch=64$).

---

## 6. HNSW Advantages and Disadvantages

### Advantages:
1. **Sub-Linear Traversal**: Resolves queries in milliseconds on millions of records, scaling logarithmically $O(\log N)$.
2. **High Recall**: Delivers $95\% - 99\%$ recall accuracy, which is highly adjustable via the $efSearch$ query parameter.
3. **Dynamic Inserts**: Supports real-time updates and incremental insertions without requiring batch rebuilding.
4. **Cache-Friendly Layouts**: Contiguous memory graph representations improve CPU cache hit rates during traversals.

### Disadvantages:
1. **High Memory Overhead**: Storing multiple edge arrays per node across multiple layers increases overall RAM footprint ($2\times - 5\times$ raw vector size).
2. **Slower Bulk Build Times**: Constructing the graph from scratch scales at $O(N \log N)$ complexity.
3. **Write Bottlenecks**: Deletion operations are computationally expensive and can fragment graph connectivity, requiring periodic index optimizations.
4. **Limited GPU Acceleration**: Pointer-heavy graph traversal algorithms are less suited for GPU thread processing compared to matrix-based clustering methods.
