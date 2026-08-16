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

/* Custom Node border overrides in 04_how_embeddings_are_created.md */
.mermaid .tokenNode rect {
    stroke: #58a6ff !important;
}
.mermaid .vectorNode rect {
    stroke: #3fb950 !important;
}
.mermaid .aggNode rect {
    stroke: #d29922 !important;
}
.mermaid .finalNode rect {
    stroke: #3fb950 !important;
    stroke-width: 2.5px !important;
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
# Session 1: How Embeddings Are Created & Structured

To understand how representations are generated, we will look at how embeddings are created, the Python code used to implement them, and how individual word vectors are combined to represent entire sentences.

---

## The Creation Process

1. **Data Ingestion**: Large text corpora (Wikipedia, news articles, book libraries) are fed into a neural network.
2. **Pre-training**: The network is trained on a self-supervised task, such as predicting missing words, counting word co-occurrences, or modeling bidirectional contexts.
3. **Weight Extraction**: Once trained, the weights of the hidden layer (often called the *Embedding Layer*) are saved. These weights contain the coordinate values for each word.
4. **Lookup Table**: These weights act as a lookup table. For any word token, its corresponding row in the weight matrix is retrieved as its vector embedding.

---

## Python Implementation: Document Retrieval via Word2Vec

Below is a complete python example showing how to train a basic Word2Vec model, compute document embeddings by averaging word vectors, and find the most relevant document for a query using cosine similarity:

```python
from gensim.models import Word2Vec
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Sample corpus
documents = [
    "Cats are playful pets.",
    "Dogs are loyal animals.",
    "Electric cars are the future of transportation."
]

# Preprocessing: lowercase and tokenize
tokenized_docs = [doc.lower().replace('.', '').split() for doc in documents]

# Train a Skip-gram (sg=1) Word2Vec model
model = Word2Vec(
    sentences=tokenized_docs, 
    vector_size=50, 
    window=2, 
    min_count=1, 
    workers=1, 
    sg=1
)

# Function to compute the average embedding for a list of tokens
def get_avg_embedding(model, doc_tokens):
    embeddings = [model.wv[word] for word in doc_tokens if word in model.wv]
    if not embeddings:
        return np.zeros(model.vector_size)
    return np.mean(embeddings, axis=0)

# Generate embeddings for each document in our library
doc_embeddings = np.array([get_avg_embedding(model, doc) for doc in tokenized_docs])

# Represent a new user query
query_tokens = ["cat"]
query_embedding = get_avg_embedding(model, query_tokens)

# Compute cosine similarities between the query vector and all document vectors
similarity_scores = cosine_similarity([query_embedding], doc_embeddings)[0]

# Find and print the document with the highest similarity score
most_similar_idx = np.argmax(similarity_scores)
print("Query:", "cat")
print("Most relevant document:", documents[most_similar_idx])
print("Similarity score:", similarity_scores[most_similar_idx])
```

---

## Types of Embeddings in NLP

We categorize embeddings based on the linguistic units they represent:

| Type | Description | Key Feature | Example |
| :--- | :--- | :--- | :--- |
| **Word Embeddings** | Maps each individual word to a single static vector. | Context-independent. | `cat` $\rightarrow [0.3, -1.2, 0.4]$ |
| **Subword Embeddings** | Breaks words into subword units (n-grams). | Handles misspelled/new words. | `unhappiness` $\rightarrow$ `un-`, `happy`, `-ness` |
| **Character Embeddings** | Represents text at the individual character level. | Robust to typographical errors. | `c`, `a`, `t` mapped individually |
| **Sentence Embeddings** | Represents an entire sentence as a single vector. | Captures global sentence meaning. | *"The dog chased the cat."* $\rightarrow$ 1 vector |

---

## Sentence Embeddings via Word Vector Averaging

A classic, simple way to represent a sentence as a single vector is by calculating the **element-wise mean** of the embeddings of all words in the sentence.

### Visual Representation of the Process

```mermaid
graph TD
    subgraph Input_Tokens ["Input Sentence: 'The dog chased the cat.'"]
        T1["'the'"]
        T2["'dog'"]
        T3["'chased'"]
        T4["'the'"]
        T5["'cat'"]
    end

    subgraph Word_Vectors [Retrieve Word Vectors]
        V1["[0.2, 0.1, 0.0]"]
        V2["[1.0, 0.8, 0.9]"]
        V3["[0.7, 0.4, 0.6]"]
        V4["[0.2, 0.1, 0.0]"]
        V5["[0.9, 1.1, 0.8]"]
    end

    subgraph Aggregation [Aggregate]
        Sum["Vector Sum:<br>[3.0, 2.5, 2.3]"]
        Mean["Divide by N=5:<br>[0.6, 0.5, 0.46]"]
    end

    T1 --> V1
    T2 --> V2
    T3 --> V3
    T4 --> V4
    T5 --> V5

    V1 & V2 & V3 & V4 & V5 --> Sum
    Sum --> Mean
    Mean --> Final["Sentence Embedding:<br>[0.6, 0.5, 0.46]"]

    class T1,T2,T3,T4,T5 tokenNode;
    class V1,V2,V3,V4,V5 vectorNode;
    class Sum,Mean aggNode;
    class Final finalNode;
```

### Numerical Walkthrough

For illustration, let's assume a 3-dimensional embedding space with the following lookup values:

* $\mathbf{v}_{\text{the}} = [0.2, 0.1, 0.0]$
* $\mathbf{v}_{\text{dog}} = [1.0, 0.8, 0.9]$
* $\mathbf{v}_{\text{chased}} = [0.7, 0.4, 0.6]$
* $\mathbf{v}_{\text{cat}} = [0.9, 1.1, 0.8]$

To calculate the sentence embedding for **"The dog chased the cat."**:

1. **Sum the vectors element-wise**:
   $$\mathbf{v}_{\text{sum}} = [0.2+1.0+0.7+0.2+0.9,\; 0.1+0.8+0.4+0.1+1.1,\; 0.0+0.9+0.6+0.0+0.8]$$
   $$\mathbf{v}_{\text{sum}} = [3.0, 2.5, 2.3]$$

2. **Divide by the total word count ($N = 5$)**:
   $$\mathbf{v}_{\text{mean}} = \left[\frac{3.0}{5}, \frac{2.5}{5}, \frac{2.3}{5}\right] = [0.6, 0.5, 0.46]$$

The resulting sentence embedding is:
$$\mathbf{v}_{\text{sentence}} = [0.6, 0.5, 0.46]$$

---

## Limitations of Word Vector Averaging

While fast and intuitive, averaging word embeddings suffers from three major flaws:
1. **Bag-of-Words Limitation (No word order)**: The sentences *"Dog bites man"* and *"Man bites dog"* yield the exact same averaged vector, even though their meanings are completely opposite.
2. **Context Blindness**: Homonyms (like *"bank"* in *"river bank"* and *"bank account"*) are represented by the same static vector, polluting the average.
3. **No Grammatical Hierarchy**: It treats all words equally, meaning filler words can dilute the contribution of key keywords.

### How Modern Models Solve This
Modern transformer models do not simply average static vectors. Instead, they process the entire sequence through self-attention, generating representations that dynamically adjust each word's coordinate depending on its position and grammatical relationship to all other words in the sentence.
