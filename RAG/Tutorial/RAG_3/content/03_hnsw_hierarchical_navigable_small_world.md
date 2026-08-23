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
    max-width: auto;
    display: flex;
    justify-content: center;
}

/* .mermaid svg {
    max-width: 100% !important;
    height: auto !important;
} */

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

```mermaid
graph TD
    subgraph LayerProbability ["Probability Distribution of Nodes by Layer"]
        direction TB
        NodeV["New Vector V"] --> ExpDecay["Draw Random Layer L"]
        ExpDecay -->|P ≈ 90%| L0["L = 0 (Base Layer Only)"]
        ExpDecay -->|P ≈ 9%| L1["L = 1 (Layers 1 and 0)"]
        ExpDecay -->|P ≈ 0.9%| L2["L = 2 (Layers 2, 1, and 0)"]
        ExpDecay -->|P ≈ 0.1%| L3["L >= 3 (Sparse Top Layers)"]
    end
```

### The Insertion Steps:

```mermaid
flowchart TD
    Start([Insert New Vector V]) --> AssignL["1. Assign Max Layer L<br>via Exponential Decay"]
    
    AssignL --> Descent["2. Descent Phase (Layers Max_Layer down to L+1)<br>Start at top entry point.<br>Perform greedy search down to find the closest node."]
    
    Descent --> Wiring["3. Wiring Phase (Layers L down to 0)<br>For each layer, connect V to neighbors."]
    
    subgraph WiringDetail ["Wiring Step Details (Per Layer)"]
        direction TB
        Search["a. Candidate Search<br>Run beam search with width = efConstruction<br>to collect candidate neighbors"] 
        --> Select["b. Neighbor Selection Heuristic<br>Choose up to M neighbors (M0 on Layer 0)<br>Diversify choices to prevent clumping"]
        --> Link["c. Bidirectional Linking<br>Link V to chosen neighbors & add back-links.<br>Prune connections if degree limit is exceeded"]
    end
    
    Wiring --> WiringDetail
    WiringDetail --> UpdateEP{"4. Is L > current Max_Layer?"}
    UpdateEP -->|Yes| NewEP["Update Index:<br>V becomes the new global entry point"] --> End([Done])
    UpdateEP -->|No| End
```

#### Visual Step-by-Step Walkthrough

Below is a step-by-step visual walkthrough of how a new vector is inserted. 

* **Scenario**: Inserting a **New Vector V** 🌟 that gets assigned maximum layer **$L = 1$**. The current index already has layers up to **Layer 2**.

> [!NOTE]
> **Key Concepts to Remember Before Reading:**
> * **Why do we assume $L = 1$?**  
>   Every time a new vector is inserted, the index runs the random exponential decay formula, which might output any layer level (e.g. $L=0, 1, 2$, etc.). We assume $L=1$ as a middle-ground example to show both **Descent** (passing through Layer 2 without connecting) and **Wiring** (connecting on Layer 1 and Layer 0).
> * **What is an "Entry Point"?**  
>   1. **Global Entry Point**: The single node on the highest layer where all searches start. A node becomes the global entry point if its randomly drawn layer $L$ is higher than the current maximum layer in the index (meaning we expand the graph upwards).
>   2. **Layer-Specific Entry Point**: The starting point for searching a lower layer. It is determined dynamically: the closest node found on Layer $k$ becomes the starting entry point for searching Layer $k-1$ when we drop down.

---

### Step 1: The Initial State
We have an existing index. Our new vector **V** has drawn a random maximum layer level $L=1$. It will live on Layer 1 and Layer 0, but not on Layer 2.

```mermaid
graph TD
    subgraph Layer2 ["Layer 2 (Highway)"]
        L2_A["Node A"] --- L2_B["Node B (Entry Point)"]
    end
    subgraph Layer1 ["Layer 1 (State Route)"]
        L1_A["Node A"] --- L1_B["Node B"]
        L1_B --- L1_C["Node C"]
    end
    subgraph Layer0 ["Layer 0 (City Streets)"]
        L0_A["Node A"] --- L0_B["Node B"]
        L0_B --- L0_C["Node C"]
        L0_C --- L0_D["Node D"]
    end
    NewNode["🌟 New Node V (L = 1)"]
```
*(Proceed to next step to start searching for where V belongs.)*

---

### Step 2: Descent Phase (Layer 2)
We start searching at the entry point of the top layer (Layer 2, Node B). We want to find the closest node on Layer 2 to guide us down.

```mermaid
graph TD
    subgraph Layer2 ["Layer 2 (Greedy Search)"]
        L2_A["Node A"] --- L2_B["Node B (Start Search Here)"]
        style L2_B fill:#f9f,stroke:#333,stroke-width:2px
    end
    subgraph Layer1 ["Layer 1"]
        L1_A["Node A"] --- L1_B["Node B"]
        L1_B --- L1_C["Node C"]
    end
    NewNode["🌟 New Node V"]
    style NewNode fill:#f96,stroke:#333,stroke-width:4px
    L2_B -.->|"Distance: 0.8"| NewNode
    L2_A -.->|"Distance: 1.2"| NewNode
```
> [!NOTE]
> **Action**: Node B is closer to V than Node A. We finish Layer 2 and drop down to Layer 1, using **Node B** as our starting point.

---

### Step 3: Descent Phase (Layer 1)
We are now searching Layer 1, starting from Node B. We want to find the node closest to V.

```mermaid
graph TD
    subgraph Layer2 ["Layer 2"]
        L2_A["Node A"] --- L2_B["Node B"]
    end
    subgraph Layer1 ["Layer 1 (Greedy Search)"]
        L1_A["Node A"] --- L1_B["Node B (Start Here)"]
        L1_B --- L1_C["Node C"]
        style L1_B fill:#f9f,stroke:#333,stroke-width:2px
        style L1_C fill:#9f9,stroke:#333,stroke-width:2px
    end
    NewNode["🌟 New Node V"]
    style NewNode fill:#f96,stroke:#333,stroke-width:4px
    L1_B -.->|"Distance: 0.8"| NewNode
    L1_C -.->|"Distance: 0.3"| NewNode
```
> [!NOTE]
> **Action**: Node C is much closer to V than Node B. 
> Since the new node belongs on Layer 1 ($L=1$), we stop the descent here. **Node C** is chosen as the starting point for wiring on Layer 1.

---

### Step 4: Wiring Phase (Layer 1)
Now we insert V into Layer 1 and connect it.

```mermaid
graph TD
    subgraph Layer1 ["Layer 1 (Wiring)"]
        L1_A["Node A"] --- L1_B["Node B"]
        L1_B --- L1_C["Node C"]
        L1_C --- NewNode["🌟 V (Linked!)"]
        style L1_C fill:#9f9,stroke:#333,stroke-width:2px
        style NewNode fill:#f96,stroke:#333,stroke-width:4px
    end
```
> [!NOTE]
> **Action**: We run a candidate search around Node C. Node C is chosen as a neighbor. We create a bidirectional link: `V <---> C`.

---

### Step 5: Drop & Wiring Phase (Layer 0)
We drop down to Layer 0. Starting at Node C, we look for neighbors for V on Layer 0.

```mermaid
graph TD
    subgraph Layer0 ["Layer 0 (Wiring)"]
        L0_A["Node A"] --- L0_B["Node B"]
        L0_B --- L0_C["Node C"]
        L0_C --- L0_D["Node D"]
        style L0_C fill:#9f9,stroke:#333,stroke-width:2px
        style L0_D fill:#9f9,stroke:#333,stroke-width:2px
        
        L0_C --- NewNode["🌟 V (Linked!)"]
        L0_D --- NewNode
        style NewNode fill:#f96,stroke:#333,stroke-width:4px
    end
```
> [!NOTE]
> **Action**: We find that Node C and Node D are the best neighbors on Layer 0. We wire `V <---> C` and `V <---> D`.

---

### Step 6: Completed Graph
The new node V is now fully integrated into the index!

```mermaid
graph TD
    subgraph Layer2 ["Layer 2"]
        L2_A["Node A"] --- L2_B["Node B"]
    end
    subgraph Layer1 ["Layer 1"]
        L1_A["Node A"] --- L1_B["Node B"]
        L1_B --- L1_C["Node C"]
        L1_C --- L1_V["🌟 V"]
        style L1_V fill:#f96,stroke:#333,stroke-width:2px
    end
    subgraph Layer0 ["Layer 0"]
        L0_A["Node A"] --- L0_B["Node B"]
        L0_B --- L0_C["Node C"]
        L0_C --- L0_D["Node D"]
        L0_C --- L0_V["🌟 V"]
        L0_D --- L0_V["🌟 V"]
        style L0_V fill:#f96,stroke:#333,stroke-width:2px
    end
```
> [!TIP]
> Now that V is connected, future searches starting from the top layer will be able to reach V via the shortcut edges.

---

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
  * **Smaller $M$**: Sparser graph, faster builds, lower memory footprint, but the graph can become "stringy" and harder to navigate.
  * *Typical Range*: $16$ to $64$.

```mermaid
graph TD
    subgraph SparseGraph ["Low M (Sparser Graph) - Fast, low memory, but fewer paths"]
        A1["Node A"] --- B1["Node B"]
        B1 --- C1["Node C"]
        C1 --- D1["Node D"]
        D1 --- E1["Node E"]
        style A1 fill:#161b22,stroke:#f85149
        style B1 fill:#161b22,stroke:#f85149
        style C1 fill:#161b22,stroke:#f85149
        style D1 fill:#161b22,stroke:#f85149
        style E1 fill:#161b22,stroke:#f85149
    end

    subgraph DenseGraph ["High M (Denser Graph) - Slow, high memory, but rich paths"]
        A2["Node A"] --- B2["Node B"]
        A2 --- C2["Node C"]
        A2 --- D2["Node D"]
        B2 --- C2["Node C"]
        B2 --- E2["Node E"]
        C2 --- D2["Node D"]
        C2 --- E2["Node E"]
        D2 --- E2["Node E"]
        style A2 fill:#161b22,stroke:#3fb950
        style B2 fill:#161b22,stroke:#3fb950
        style C2 fill:#161b22,stroke:#3fb950
        style D2 fill:#161b22,stroke:#3fb950
        style E2 fill:#161b22,stroke:#3fb950
    end
```

---

### $efConstruction$ and $efSearch$ (Search Breadth)
* **$efConstruction$ (Build-time)**: The number of candidate neighbors evaluated during node insertion.
* **$efSearch$ (Query-time)**: The size of the candidate list evaluated during search traversal.
* **Trade-off**:
  * **Larger $ef$**: Keeps a larger queue of candidate nodes to explore. This prevents the search from getting stuck in "local minima" (dead ends) and yields high accuracy/recall, but increases latency.
  * *Typical Range for $efConstruction$*: $64$ to $200$.
  * *Typical Range for $efSearch$*: often set dynamically to $5\times$ to $10\times$ the requested top-$k$ limit (e.g. $efSearch=64$ for $k=10$).

```mermaid
graph TD
    subgraph LowEF ["Low ef (ef = 1) - Greedy Search"]
        direction TB
        Start1([Query Q]) --> Node1["Current Node (Best Node)"]
        Node1 -->|Only follow single closest neighbor| Node2["Next Node (Dead End)"]
        Node2 -->|Stuck! Cannot back-track| End1([Finish - Missed True Nearest Neighbor])
        style Node2 fill:#161b22,stroke:#f85149
    end

    subgraph HighEF ["High ef (ef = 4) - Beam Search"]
        direction TB
        Start2([Query Q]) --> Queue["Active Search Queue: [Node A, Node B, Node C, Node D]"]
        Queue -->|Track and explore all 4 in parallel| Paths["Multiple Parallel Paths Explorations"]
        Paths -->|Finds best path| End2([Finish - Successfully Found True Nearest Neighbor])
        style End2 fill:#161b22,stroke:#3fb950
    end
```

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
