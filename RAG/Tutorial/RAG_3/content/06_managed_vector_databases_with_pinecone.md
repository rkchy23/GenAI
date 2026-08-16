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

# Session 3: Managed Vector Databases with Pinecone

While in-memory libraries like FAISS are highly effective for local testing and batch scripts, production architectures require managed databases to handle scaling, persistence, replication, and networking automatically.

**Pinecone** is a cloud-native, fully managed vector database designed for high-performance semantic search at scale.

---

## The Managed Search Architecture

Pinecone manages sharding, replication, and query routing in the cloud:

```mermaid
graph TD
    subgraph Client_App ["User Application"]
        Query["Query: 'AI in simulations'"]
        Filter["Filter: department == 'HR'"]
    end

    subgraph Pinecone_Cloud ["Pinecone Cloud Service (Managed)"]
        direction TB
        API["REST / gRPC Gateway"] --> Route{"Route by Namespace"}
        Route --> Index["Index Segments (HNSW/IVF)"]
        Index --> Search["Approximate Search Scan"]
        Search --> MetaFilter{"Metadata Filter Store<br>(Check: department == 'HR')"}
        MetaFilter --> FilteredResults["Candidate Matches"]
    end

    Client_App -->|1. REST/gRPC Call| API
    FilteredResults -->|2. Return Top-K + Metadata Payload| Client_App

    class Client_App,Pinecone_Cloud defaultNode;
```

---

## FAISS vs. Pinecone

| Operational Vector | FAISS (Local Library) | Pinecone (Managed Cloud DB) |
| :--- | :--- | :--- |
| **Deployment Model** | Self-hosted. Runs directly inside your application memory. | Fully managed SaaS cloud service. |
| **Cluster Scaling** | You must design custom sharding and distribution logic. | Scales automatically via compute pods or serverless partitions. |
| **Data Persistence** | Manual. You write code to serialize/deserialize indices to disk. | Managed automatically with high availability and cloud replication. |
| **API Layer** | None. You must build your own service wrappers (e.g. FastAPI). | Complete REST, gRPC, and SDK endpoints provided. |
| **Metadata Filtering** | Requires custom code extensions to filter vectors post-search. | Built-in metadata filtering evaluated *during* approximate search. |
| **Cost Profile** | Fits standard infrastructure costs (RAM/CPU utilization). | Pay-as-you-go based on storage volume and query workloads. |

---

## 1. Initializing and Creating a Serverless Index

To deploy a serverless Pinecone index, we initialize the client, check for existing configurations, and define the index dimensions and distance metric.

```python
from pathlib import Path
from pinecone import Pinecone, ServerlessSpec

API_KEY = Path("api_key.txt").read_text().strip()
INDEX_NAME = "vectordbsearch"

# Initialize Pinecone Client
pc = Pinecone(api_key=API_KEY)

# Create index if it does not already exist
existing_indexes = [ix.name for ix in pc.list_indexes()]
if INDEX_NAME not in existing_indexes:
    pc.create_index(
        name=INDEX_NAME,
        dimension=384,  # Dimension output of paraphrase-MiniLM-L6-v2
        metric="cosine",  # Match using cosine similarity
        spec=ServerlessSpec(cloud="aws", region="us-east-1")
    )

# Connect to the Index Data Plane
index = pc.Index(INDEX_NAME)
```

---

## 2. Ingesting Documents with Headings as Metadata

To enrich search results, we parse HTML files, extract heading texts ($h_1$ to $h_6$) to construct search keyword tags, and upsert document vector embeddings along with structured metadata.

```python
import time
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer

# Load embedding model (384-dimensional vector output)
model = SentenceTransformer("sentence-transformers/paraphrase-MiniLM-L6-v2")
HTML_DIR = Path(r"C:\Rajesh\Aprompt Engineering\RAG\Tutorial\RAG_3\html_documents")

# Loop through HTML documents and extract fields
for file_path in HTML_DIR.glob("*.html"):
    with open(file_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
    
    # Extract headings to compile as metadata headings
    headings = [h.get_text(strip=True) for h in soup.find_all(['h1','h2','h3','h4','h5','h6'])]
    headings_text = " | ".join(headings) if headings else "No headings"
    
    # Generate keyword tag tokens
    keywords = list({word.lower() for heading in headings for word in heading.split()})
    
    # Create text block to encode
    text_for_embedding = " ".join(headings) if headings else soup.get_text(strip=True)
    embedding = model.encode(text_for_embedding).tolist()
    
    # Construct metadata dictionary
    metadata = {
        "file_name": file_path.name,
        "headings": headings_text,
        "created_at": int(time.time()),
        "heading_keywords": keywords
    }
    
    # Upsert to Pinecone (overwrites if ID matches)
    index.upsert([(file_path.stem, embedding, metadata)])

print("Documents ingested into Pinecone successfully.")
```

---

## 3. Querying and Metadata Filtering

Pinecone evaluates metadata filter constraints concurrently during similarity matching, pruning search partitions to return highly focused results.

```python
query = "AI in simulations"
query_embedding = model.encode(query).tolist()

# Search with metadata filtering constraint
search_results = index.query(
    vector=query_embedding,
    top_k=5,
    include_values=False,
    include_metadata=True,
    filter={
        "heading_keywords": {"$in": ["ai"]}  # Limit matches to documents tagged with "ai"
    }
)

print("\nPinecone Search Results (Filtered):")
for match in search_results["matches"]:
    print(f"ID: {match['id']} | Score: {match['score']:.4f}")
    print(f"File: {match['metadata']['file_name']}")
    print(f"Headings: {match['metadata']['headings']}")
    print("---")
```

---

## 4. Pinecone Metadata Filter Reference

Pinecone metadata filters support MongoDB-style operators. Below are common syntax examples:

### Exact Equality match
```json
{ "file_name": { "$eq": "document_7.html" } }
```

### List Membership check
```json
{ "heading_keywords": { "$in": ["ai", "machine"] } }
```

### Multiple Keyword check (AND Logic)
```json
{
  "$and": [
    { "heading_keywords": { "$in": ["ai"] } },
    { "heading_keywords": { "$in": ["robotics"] } }
  ]
}
```

### Numerical Comparison
```json
{ "created_at": { "$gte": 1723075200 } }
```

### Numerical Range
```json
{ "created_at": { "$gte": 1722470400, "$lte": 1723248000 } }
```

### Exclusion filter
```json
{ "heading_keywords": { "$nin": ["draft", "test"] } }
```

---

## Session Summary

1. **Precomputing Embeddings is Essential**: Real-time vector calculation of large databases at query time is computationally impossible. PERSISTENT precomputing is the only scalable layout.
2. **Specialized Indexes Solve Scale**: B-Trees, Hashes, and Inverted indexes fail for high-dimensional semantics due to the *curse of dimensionality*. specialized Approximate Nearest Neighbor (ANN) index algorithms are mandatory.
3. **ANN Trade-off**: Exact search guarantees $100\%$ recall but incurs $O(N)$ query latencies, while ANN algorithms achieve sub-100ms searches with minor recall adjustments.
4. **HNSW vs. IVF Indexing**: HNSW constructs a multi-layer shortcut graph that traverses quickly at the cost of high RAM consumption. IVF clusters vectors into Voronoi cells, reducing memory usage but requiring a centroid training phase.
5. **FAISS vs. Pinecone**: FAISS provides a local in-memory C++ library that gives absolute index control, whereas Pinecone serves as a cloud-native, fully managed SaaS offering that automates persistence, replication, and metadata filtering.
