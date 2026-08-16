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

# Session 2: Document Chunking Strategies

In RAG systems, a high-stakes decision occurs before the LLM ever receives the prompt: **How do we segment our documents for indexing and retrieval?**

This process is called **text chunking**. If you chunk documents poorly, you will feed the LLM incorrect context, and the system will produce confident nonsense.

---

## Why Naive Chunking Fails

A common beginner mistake is splitting documents strictly by size:
> *"Let's slice our text every 300 words and call it a day."*

However, static boundaries ignore sentence structure, meaning, and relationships.

### Scenario: The Split-Clarity Failure
Consider this excerpt from a lending policy manual:

* **Paragraph A**: *"Loan renewal is available for Tier 1 and Tier 2 cities. Customers must have a repayment score above 700 and no defaults in the last 12 months. Maximum renewal amount is..."*
* **Paragraph B**: *"...₹1,00,000 for salaried customers and ₹50,000 for self-employed customers. However, customers in rural areas are only eligible for fresh loans, not renewals."*

If a naive chunker cuts this document in half directly between Paragraph A and B:
* **The Query**: *"Can self-employed customers in Tier 2 cities apply for loan renewal?"*
* **Retrieval Outcome 1**: If the retriever only pulls Chunk B (matching `"self-employed"` and `"loan renewal"`), the LLM reads: *"...₹50,000 for self-employed customers. However, customers in rural areas..."*. Missing the city validation rules in Chunk A, the LLM will assume the customer is ineligible or hallucinate the city requirements.
* **Retrieval Outcome 2**: If the retriever only pulls Chunk A, the LLM reads the city eligibility rules but lacks the limit details for self-employed borrowers, failing to answer the user's question.

Poor chunking causes silent retrieval failures that manifest as incorrect or incomplete answers.

---

## Core Chunking Strategies

The following diagram illustrates how a single document is partitioned differently depending on the chunking strategy:

```mermaid
graph TD
    subgraph Original_Doc ["Original Document"]
        D["Section 1: Loan Eligibility. Applicants must be 21+.<br>Section 2: Disbursal. Disbursal takes 48 hours.<br>Section 3: Defaults. Missing EMIs leads to penalties."]
    end

    subgraph Fixed_Size ["Fixed-Size Chunking (Size=25, Overlap=5)"]
        direction LR
        FC1["Chunk 1: Section 1: Loan Eligibility. Applicants must"]
        FC2["Chunk 2: must be 21+. Section 2: Disbursal. Disbursal"]
        FC3["Chunk 3: Disbursal takes 48 hours. Section 3: Defaults."]
    end

    subgraph Hierarchical ["Hierarchical Chunking (By Document structure)"]
        direction LR
        HC1["Chunk 1 (Section 1):<br>Loan Eligibility. Applicants must be 21+."]
        HC2["Chunk 2 (Section 2):<br>Disbursal. Disbursal takes 48 hours."]
        HC3["Chunk 3 (Section 3):<br>Defaults. Missing EMIs leads to penalties."]
    end

    subgraph Semantic ["Semantic Chunking (Split by topic distance)"]
        direction LR
        SC1["Chunk 1 (Topic: Eligibility):<br>Section 1: Loan Eligibility. Applicants must be 21+."]
        SC2["Chunk 2 (Topic: Timelines & Penalties):<br>Section 2: Disbursal takes 48h. Section 3: Defaults attract penalties."]
    end

    D --> Fixed_Size
    D --> Hierarchical
    D --> Semantic

    class Original_Doc,Fixed_Size,Hierarchical,Semantic defaultNode;
```

### Detailed Breakdown

| Strategy | Mechanism | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Fixed-Size Chunking** | Splits text into chunks of a set token/character size, keeping a small overlap (e.g., 10-15%) between consecutive chunks. | Fast, simple, guarantees constant token size. | Frequently splits sentences, clauses, or logical paragraphs in half. |
| **Hierarchical Chunking** | Follows the document's native structure (e.g., separating by Section headers, sub-sections, paragraphs, then sentences). | Aligns context to document sections; ideal for user manuals and reports. | Requires specialized markdown/HTML parsing logic. |
| **Semantic Chunking** | Measures the semantic vector similarity of consecutive sentences, splitting the text only when similarity falls below a threshold (meaning the topic has changed). | Preserves cohesive ideas; prevents semantic leakage across unrelated sentences. | Slower (requires passing sentences through an embedding model) and needs parameter tuning. |

---

## Python Demonstration

The code below implements all three chunking strategies using Python:

```python
import re
from nltk.tokenize import sent_tokenize
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Sample policy document
sample_text = """
Section 1: Loan Eligibility
To qualify for a personal loan, the customer must be between 21 and 60
years old, have a minimum salary of ₹25,000, and a credit score above 700.

Section 2: Disbursal and Timelines
Loan disbursal typically occurs within 48 hours of approval. Delays can
occur due to incomplete documentation.

Section 3: EMI Defaults
If the customer misses 2 or more EMIs, penalties apply. Further defaults
may lead to legal action or freezing of accounts.

Section 4: Foreclosure
Customers can foreclose their loan after 6 EMIs have been paid. A
foreclosure fee of 2% is applicable.
"""

# ---------------------------
# 1. Fixed-Size Chunking
# ---------------------------
def fixed_size_chunking(text, chunk_size=40, overlap=10):
    tokens = text.split()
    chunks = []
    start = 0
    while start < len(tokens):
        end = start + chunk_size
        chunk = ' '.join(tokens[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

# ---------------------------
# 2. Hierarchical Chunking
# ---------------------------
def hierarchical_chunking(text):
    # Splits on Section header boundaries
    sections = re.split(r'\n(?=Section \d+:)', text.strip())
    return [sec.strip() for sec in sections if sec.strip()]

# ---------------------------
# 3. Semantic Chunking
# ---------------------------
def semantic_chunking(text, threshold=0.75):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    sentences = sent_tokenize(text)
    embeddings = model.encode(sentences)

    chunks = []
    current_chunk = [sentences[0]]
    for i in range(1, len(sentences)):
        # Compare current sentence to the previous sentence
        sim = cosine_similarity([embeddings[i]], [embeddings[i-1]])[0][0]
        if sim >= threshold:
            current_chunk.append(sentences[i])
        else:
            chunks.append(' '.join(current_chunk))
            current_chunk = [sentences[i]]
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    return chunks

# Run and Display Results
fixed_chunks = fixed_size_chunking(sample_text, chunk_size=40, overlap=10)
hierarchical_chunks = hierarchical_chunking(sample_text)
semantic_chunks = semantic_chunking(sample_text, threshold=0.75)

print(f"Fixed-Size Chunks count: {len(fixed_chunks)}")
print(f"Hierarchical Chunks count: {len(hierarchical_chunks)}")
print(f"Semantic Chunks count: {len(semantic_chunks)}")
```

---

## Production Frameworks: LangChain and LlamaIndex

To deploy these strategies at scale, developers rely on orchestration libraries that manage document parsing, chunk metadata, and vector storage.

### 1. LangChain
LangChain provides robust, customizable text-splitting utilities:
* `RecursiveCharacterTextSplitter`: Iteratively splits text by a sequence of characters (new lines, spaces, words) until chunks fit the target size, keeping paragraphs and sentences together where possible.
* `TokenTextSplitter`: Splits text strictly by model token count to prevent context window overflows.
* **Metadata Tracking**: Automatically assigns metadata tags (e.g., document source, page number, chapter title) to chunks for structured filtering.

### 2. LlamaIndex
LlamaIndex focuses on indexing and connecting heterogeneous data sources to LLMs:
* **Node Parsing**: Treats document chunks as `Nodes` that retain parent-child relationships, allowing parent context retrieval when a child chunk is matched.
* **Hierarchical Indexing**: Enables building multi-tier index structures (e.g., query indices mapped to summaries, which point to raw section nodes).
* **Index Syncing**: Detects changes in source files (e.g., updated PDFs) and updates the vector database incrementally.
