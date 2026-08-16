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
# Session 1: Traditional Text Representations (Pre-Neural Era)

Before neural networks and dense vector embeddings, search engines like Google clustered documents and retrieved relevant links using statistical word-counting techniques. Understanding these techniques highlights the limitations they posed and why embeddings were needed.

---

## 1. The Bag of Words (BOW) Era

In the 1990s, search systems relied on counting occurrences. The **Bag of Words (BOW)** model represents a document as a list of words along with their frequency counts, discarding word order, grammar, and syntax.

### Example: BOW Vectors
Consider the following two documents:
* **Document 1**: *"Cats are lovely pets."*
* **Document 2**: *"Dogs and cats make great pets."*

Our joint vocabulary is:
$$\{\text{cats, dogs, lovely, are, and, make, great, pets}\}$$

We can represent each document as a frequency vector:

| Word | Document 1 Frequency | Document 2 Frequency |
| :--- | :---: | :---: |
| **cats** | 1 | 1 |
| **dogs** | 0 | 1 |
| **lovely** | 1 | 0 |
| **are** | 1 | 0 |
| **and** | 0 | 1 |
| **make** | 0 | 1 |
| **great** | 0 | 1 |
| **pets** | 1 | 1 |

Thus, our document vectors are:
* $\mathbf{v}_{\text{Doc 1}} = [1, 0, 1, 1, 0, 0, 0, 1]$
* $\mathbf{v}_{\text{Doc 2}} = [1, 1, 0, 0, 1, 1, 1, 1]$

When a user searches for *"cat pets"*, the query is converted into a vector $[1, 0, 0, 0, 0, 0, 0, 1]$ and matched against document vectors using dot product similarity to find the highest-frequency match.

### Why Bag of Words Falls Short
* **No Semantic Understanding**: BOW treats synonyms (like `"cat"` and `"kitty"`) as completely independent dimensions.
* **Stop Word Dominance**: Extremely common words (like `"the"`, `"and"`, `"are"`) dominate the counts, even though they carry little information about the actual topic of the document.

---

## 2. TF-IDF: Term Frequency – Inverse Document Frequency

To address the issue of common words overshadowing informative ones, researchers developed **TF-IDF**. This method scores words higher if they appear frequently in a specific document, but dampens their scores if they are common across the entire library of documents.

```mermaid
graph TD
    TFIDF["TF-IDF Score<br>Term Frequency x Inverse Document Frequency"]
    TF["Term Frequency (TF)<br>Local importance in this document"]
    IDF["Inverse Document Frequency (IDF)<br>Global uniqueness across all documents"]
    
    TFIDF -->|"Multiplies"| TF
    TFIDF -->|"Multiplies"| IDF

    TF_Formula["TF = Count of term t in Doc / Total terms in Doc"]
    IDF_Formula["IDF = log_e( Total Docs / Docs containing term t )"]

    TF --> TF_Formula
    IDF --> IDF_Formula
```

### Mathematical Formulas

#### Term Frequency (TF)
Measures how frequently a term $t$ appears in a document $d$:
$$\text{TF}(t, d) = \frac{\text{Number of times term } t \text{ appears in document } d}{\text{Total number of terms in document } d}$$

#### Inverse Document Frequency (IDF)
Measures how rare or common a term $t$ is across the entire corpus $D$:
$$\text{IDF}(t, D) = \log_e \left( \frac{\text{Total number of documents in corpus } D}{\text{Number of documents containing term } t} \right)$$

#### TF-IDF Score
The final score is the product of these two metrics:
$$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \text{IDF}(t, D)$$

---

## TF-IDF in Action

Consider three documents:
* **Doc 1**: *"Cats are great pets."*
* **Doc 2**: *"Dogs are great pets."*
* **Doc 3**: *"Cats and dogs can be friends."*

If a user searches for **"cats friends"**:
* The word **"cats"** appears in Doc 1 and Doc 3, so its IDF is low.
* The word **"friends"** only appears in Doc 3, so its IDF is high.
* The word **"are"** appears in Doc 1 and Doc 2, so its IDF is low.

Calculating the search scores:
1. **Doc 1** gets a small score (contains only the common word "cats").
2. **Doc 2** gets a zero score (contains none of the query words).
3. **Doc 3** gets the highest score (contains "cats" and the rare word "friends").

As a result, Doc 3 is retrieved first. While TF-IDF is highly effective for exact-keyword search, it still fails when queries use synonyms or different phrasing (e.g. searching for *"feline companions"* instead of *"cats friends"*).
