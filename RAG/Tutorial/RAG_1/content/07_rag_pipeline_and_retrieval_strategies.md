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
# Session 1: The RAG Pipeline & Retrieval Strategies

A standard Retrieval-Augmented Generation (RAG) pipeline operates in two distinct phases: **Retrieval** (finding relevant facts) and **Generation** (reading those facts to generate an answer).

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Retriever as Retriever (SBERT)
    participant KB as Vector Database (Knowledge Base)
    participant Generator as Generator LLM (GPT/Gemini)

    User->>Retriever: Ask: "How do I take care of a kitten?"
    Retriever->>Retriever: Encode query to vector
    Retriever->>KB: Semantic search (Cosine similarity)
    KB-->>Retriever: Return Top-K relevant chunks
    Retriever->>Generator: Construct prompt (Context Chunks + Question)
    Note over Generator: Prompt:<br>Context: [Retrieved chunks]<br>Question: "How do I..."
    Generator->>Generator: Generate answer grounded in context
    Generator-->>User: Return accurate, hallucination-free response
```

---

## Step 1: The Retriever (Pulling Relevant Documents)
The retriever searches a collection of document embeddings to extract the most semantically similar text segments.

Below is a complete implementation using SBERT (`sentence-transformers`) to retrieve relevant documents:

```python
from sentence_transformers import SentenceTransformer, util

# 1. Populate the knowledge base
documents = [
    "Cats are playful and independent pets.",
    "Electric cars are eco-friendly vehicles.",
    "Dogs are loyal and friendly animals.",
    "Kitten care includes feeding, grooming, and vaccinations."
]

# 2. Initialize SBERT encoder
model = SentenceTransformer('all-MiniLM-L6-v2')

# 3. Encode all documents to embedding vectors
doc_embeddings = model.encode(documents, convert_to_tensor=True)

# 4. User asks a question
query = "How do I take care of a kitten?"

# 5. Encode the user query
query_embedding = model.encode(query, convert_to_tensor=True)

# 6. Compute cosine similarity scores
cosine_scores = util.cos_sim(query_embedding, doc_embeddings)[0]

# 7. Extract the top-2 most relevant documents
top_results = cosine_scores.argsort(descending=True)[:2]

print("Query:", query)
print("\nRetrieved Context Documents:")
for idx in top_results:
    print(f"Score: {cosine_scores[idx]:.4f} | Document: {documents[idx]}")
```

### Retrieval output analysis:
* The retriever encodes both the query and documents into vectors.
* Cosine similarity is computed across all documents.
* Even though the documents do not match the exact words of the query, SBERT matches the query *"How do I take care of a kitten?"* to *"Kitten care includes feeding, grooming, and vaccinations."* because they share semantic meaning.

---

## Step 2: The Generator (LLM Synthesis)
The retriever forwards the top-scoring documents along with the original question to a generator Large Language Model (e.g., GPT, Gemini, Llama).

### The Unified Prompt
The system formats the context and query into a structured prompt:

```text
Context:
1. "Kitten care includes feeding, grooming, and vaccinations."
2. "Cats are playful and independent pets."

Question: How do I take care of a kitten?

Answer:
```

### Response Generation
By reading the provided context before generating a response, the LLM is restricted to using verified facts, which reduces hallucinations and anchors the answer in ground-truth documentation.

$$\text{Retriever} \rightarrow \text{"Find the right pages."}$$
$$\text{Generator} \rightarrow \text{"Read and explain those pages."}$$

---

## Key RAG Retrieval Strategies

RAG systems rarely feed entire documents into the LLM. Instead, they use optimization strategies to prepare the retrieved context.

| Strategy | Definition | Why it matters |
| :--- | :--- | :--- |
| **Chunking** | Splitting long documents into smaller, coherent text blocks (e.g., 200–500 tokens). | Prevents exceeding context window limits and avoids polluting vector embeddings. |
| **Top-K Selection** | Selecting only the top $K$ (e.g., top 3 or 5) most relevant chunks. | Balances the amount of context provided with the LLM's speed and input cost. |
| **Reranking** | Scoring retrieved chunks with a slower, more accurate cross-encoder model. | Re-orders chunks to ensure the absolute most relevant information is placed first. |
| **Summarization** | Compressing retrieved chunks using a summary model. | Fits larger volumes of information into tight context windows. |

---

## External Knowledge Bases
For enterprises, the external knowledge base indexing the data could consist of:
* Internal Wikis & Confluence pages
* Customer manuals & product FAQs (PDFs)
* Live data streams or news feeds
* Structural SQL or NoSQL databases

In upcoming sessions, we will discuss how to build, chunk, index, and query these databases to create robust, production-ready RAG applications.
