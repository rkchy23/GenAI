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
# Session 1: The Evolution of Word Embeddings

Understanding the history of word embeddings helps us appreciate why modern RAG retrieval is so effective. Each model below represents a major breakthrough in how AI captures linguistic meaning.

```mermaid
timeline
    title Evolution of Embedding Models
    2013 : Word2Vec (Google) : CBOW & Skip-gram architectures <br> Introduces vector arithmetic: King - Man + Woman = Queen
    2014 : GloVe (Stanford) : Global Vectors for Word Representation <br> Compresses global word co-occurrence statistics
    2016 : FastText (Facebook) : Subword-level embeddings <br> Handles out-of-vocabulary (OOV) words using subword n-grams
    2018 : ELMo (Allen NLP) : Deep Contextualized Word Representations <br> Solves homonyms by dynamically changing vectors based on context
         : BERT (Google) : Bidirectional Encoder Representations <br> Uses Transformer self-attention to read sentences bidirectionally
```

---

## 1. Word2Vec (Google, 2013)
### *Predicting Words from Their Neighbors*
Led by Tomas Mikolov, a research team at Google proposed training a simple neural network to predict a missing word given its surrounding context words. They fed the model billions of sentences from Wikipedia and Google News on a fill-in-the-blank task:
$$\text{"The cat sat on the [blank]."}$$

By training on this simple task, they discovered that one of the network's hidden layers (the output weights) encoded words as dense vectors. These vectors naturally clustered words with similar meanings together.

#### Vector Math & Semantic Algebra
Word2Vec showed that semantic relationships could be represented as vector arithmetic:
$$\mathbf{v}_{\text{King}} - \mathbf{v}_{\text{Man}} + \mathbf{v}_{\text{Woman}} \approx \mathbf{v}_{\text{Queen}}$$

It was the first time AI represented abstract semantic analogies numerically.

---

## 2. GloVe: Global Vectors (Stanford, 2014)
### *Counting Global Word Pairs*
The Stanford NLP team approached word embeddings from a statistical angle. Instead of predicting missing words sequentially in a window, they analyzed how often words appear together (co-occur) across an entire dataset.

1. They constructed a massive global co-occurrence matrix (e.g., counting how many times `"cat"` and `"fur"` appear in the same window).
2. They used matrix factorization algorithms to compress this huge matrix into low-dimensional dense vectors.

**Result**: Word vectors where the geometric distance directly reflects the global statistical association of words.

---

## 3. FastText (Facebook AI, 2016)
### *Understanding Subwords*
Facebook engineers solved a major limitation of Word2Vec and GloVe: **Out-of-Vocabulary (OOV) words**. If a word was not present in the training dictionary (e.g., a misspelling like `"embeddify"` or a new slang word), older models could not produce a vector for it.

FastText solved this by breaking words into smaller character chunks (n-grams):
$$\text{"cats"} \rightarrow \text{["<ca", "cat", "ats", "ts>"]}$$

* Instead of storing one vector per word, FastText learns vectors for the subword pieces.
* To represent a word, it averages the vectors of its constituent subwords.
* This allows the model to generate meaningful embeddings for brand-new or misspelled words based on familiar prefixes, suffixes, and roots.

---

## 4. ELMo (Allen Institute for AI, 2018)
### *Context Matters*
Prior to 2018, embeddings were **static**. The word `"bank"` always received the exact same vector, whether it appeared in:
* Sentence A: *"He sat by the river **bank**."*
* Sentence B: *"She deposited money in the **bank**."*

ELMo (Embeddings from Language Models) introduced dynamic, context-aware embeddings. It used deep recurrent neural networks (LSTMs) trained on language modeling to generate word vectors *in real-time* based on the surrounding sentence. Thus, `"bank"` in Sentence A and Sentence B receive completely different vector representations.

---

## 5. BERT (Google, 2018)
### *Deep Context, Deep Connections*
BERT (Bidirectional Encoder Representations from Transformers) marked a revolution in NLP. Unlike previous architectures that read sentences sequentially (either left-to-right or right-to-left), BERT reads the entire sentence in both directions simultaneously using the Transformer self-attention mechanism.

BERT was pre-trained on two tasks:
1. **Masked Language Modeling (MLM)**: Guessing hidden words inside sentences:
   $$\text{"The [MASK] sat on the mat."}$$
2. **Next Sentence Prediction (NSP)**: Determining if Sentence B logically follows Sentence A.

BERT's context-aware embeddings captured sentence structure and word interactions with unprecedented depth, forming the foundation of modern semantic search and RAG retrievers.
