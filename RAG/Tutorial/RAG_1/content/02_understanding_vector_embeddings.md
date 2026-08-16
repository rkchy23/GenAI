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
# Session 1: Understanding Vector Embeddings

## Introduction to Embeddings: How AI "Understands" Meaning
To perform retrieval, our RAG system must search for knowledge similar to a user's query. But how does an AI measure the similarity between words, sentences, or documents?

---

## Why Tokens Fall Short
When an AI processes text, the first step is **tokenization**—breaking the text down into small pieces (tokens) and mapping them to numerical IDs.
For example, the sentence *"A dog chased a cat."* might be tokenized into:
$$\text{"A dog chased a cat."} \rightarrow [102, 982, 4001, 102, 512]$$

Here is the problem: **Token IDs are arbitrary labels.**
* The token ID for `"cat"` might be `512`.
* The token ID for `"dog"` might be `982`.
* The token ID for `"saxophone"` might be `8848`.

Just by looking at the numbers `512` and `982`, there is no mathematical reason to deduce that `"cat"` and `"dog"` are closely related animals, whereas `"cat"` and `"saxophone"` are completely different concepts.

> **Analogy**: Assigning token IDs is like assigning every book in a library a random serial number. If you search for similar books solely by their serial numbers, you will never find related topics grouped together.

Tokens help break down language, but they cannot capture **context** or **semantic similarity**.

---

## Stepping Into Vector Space
To allow an AI to recognize semantic relationships, we need a way to represent text as numbers that capture meaning.

### 1-Dimensional Representation (The Simple Shelf)
Imagine arranging books on a 1-dimensional shelf by topic similarity:
* $\text{cat} = 2.1$
* $\text{dog} = 2.3$
* $\text{tiger} = 2.7$
* $\text{car} = 9.5$

Now, `"cat"` and `"dog"` are close neighbors, while `"car"` is far away. This is better, but a single dimension is too restrictive. What about the relationships between `"cat"` and `"tiger"` (felines) vs `"cat"` and `"dog"` (household pets)? 

### 2-Dimensional Representation (The Semantic Map)
By adding a second dimension, we create a 2D map. Words are plotted as coordinates $(x, y)$, which are represented mathematically as **2-element vectors**.
* $\text{cat} = [2.1, 2.2]$
* $\text{dog} = [2.3, 2.1]$
* $\text{car} = [8.5, 9.0]$

Now, the AI can measure semantic similarity by calculating the **geometric distance** (or cosine similarity) between these coordinate points.

```mermaid
graph TD
    subgraph Semantic_Space [2D Embedding Space]
        direction LR
        subgraph Animals [Animal Cluster]
            cat("🐱 cat [2.1, 2.2]")
            dog("🐶 dog [2.3, 2.1]")
            kitten("🐱 kitten [2.1, 2.3]")
            tiger("🐯 tiger [2.8, 1.9]")
        end
        subgraph Vehicles [Vehicle Cluster]
            car("🚗 car [8.5, 9.0]")
            truck("🚚 truck [8.7, 9.2]")
        end
        subgraph Instruments [Instrument Cluster]
            saxophone("🎷 saxophone [1.2, 8.5]")
        end
    end
    
    cat -. "Close distance (similar context)" .-> dog
    cat -. "Near identical" .-> kitten
    cat -- "Far distance (unrelated)" --> car
    cat -- "Far distance (unrelated)" --> saxophone
```

---

## High-Dimensional Embeddings
Real-world AI systems don't stop at 2D or 3D coordinates. They map words into high-dimensional vector spaces (typically ranging from **384** to **1536** dimensions).

While we cannot visualize 1000-dimensional space, the underlying math remains identical:
$$\text{Similar meaning} \rightarrow \text{Similar vector coordinates} \rightarrow \text{Close distance in space}$$

This high-dimensional map allows the AI to capture subtle nuances including:
* Synonyms and antonyms
* Grammatical relationships
* Sentiment, intent, and tone

---

## How Neural Networks Learn Meaning
How are these coordinates determined? Researchers trained neural networks on massive text corpora (such as Wikipedia, books, and the internet) to solve a prediction problem: **predicting the next word in a sentence**.

Consider the sentences:
1. *"She adopted a **kitten** from the shelter."*
2. *"She adopted a **cat** from the shelter."*

Because the words `"kitten"` and `"cat"` appear in nearly identical contexts, the neural network learns to pull their vector representations close together in the embedding space, even if the two words never actually appear in the same document.

### Example vectors in a 4D space:
* $\mathbf{v}_{\text{cat}} = [0.25, -1.70, 0.84, 2.10]$
* $\mathbf{v}_{\text{dog}} = [0.30, -1.50, 0.90, 2.00]$
* $\mathbf{v}_{\text{car}} = [5.20, 2.10, -3.40, 0.70]$

Observe how $\mathbf{v}_{\text{cat}}$ and $\mathbf{v}_{\text{dog}}$ are numerical near-twins, whereas $\mathbf{v}_{\text{car}}$ is located in a completely different neighborhood. 

This list of numbers is the **vector embedding**. It acts as the invisible coordinate map that lets AI understand the meaning behind language.
