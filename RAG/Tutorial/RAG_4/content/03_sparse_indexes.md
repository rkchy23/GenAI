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
    max-width: 750px;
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

# Module 3: Sparse Indexes

## 1. Sparse Indexes: Precision Through Exact Matching
Sparse indexes store sparse vectors—high-dimensional representations where most values are zero, with only a few non-zero values indicating specific term relevance. The most common sparse methods include TF-IDF, BM25, and learned sparse models like SPLADE.

### BM25 (Best Match 25)
BM25 is one of the most widely used ranking algorithms in information retrieval systems. It ranks documents based on term frequencies and document lengths. You can think of it as an advanced version of TF-IDF (Term Frequency–Inverse Document Frequency).

### Key Characteristics of Sparse Vectors
* Majority of dimensions are zero (typically 99%+ sparsity).
* Stored efficiently as key-value pairs showing only non-zero positions.
* Enable exact keyword matching and term-specific retrieval.
* Dimension count often matches the vocabulary size (e.g. 30,522 for BERT-based tokenizers).

Sparse indexes excel at lexical search. They are particularly valuable for domain-specific terminology, proper nouns, stock tickers, or cases requiring exact term matching.

---

## 2. Sparse Index Architecture
Sparse indexes leverage **inverted index** data structures that map each vocabulary term to a postings list of documents containing it. 

### MaxScore Algorithm
Pinecone's sparse implementation uses the **MaxScore** algorithm for efficient retrieval:
1. Query terms are mapped to their vocabulary positions.
2. Inverted postings lists identify candidate documents containing the query terms.
3. The MaxScore algorithm scores documents in an optimized order.
4. Documents with guaranteed low relevance are pruned early without scoring them fully.
5. Top results are returned based on the dot product of the sparse query and document vectors.

---

## 3. Can We Build Sparse Indexes in FAISS?
You cannot easily build a native sparse (inverted index) in FAISS, because FAISS is built specifically for dense (and binary) approximate nearest neighbor (ANN) search. It has no inverted index postings lists, text tokenization pipelines, analyzers, or lexical scoring primitives.

However, you can wrap sparse text signals into FAISS in two simple ways:
1. **TF-IDF $\rightarrow$ Random Hyperplane Hashing** $\rightarrow$ FAISS `IndexLSH` (binary hashing ANN).
2. **TF-IDF $\rightarrow$ TruncatedSVD (LSI)** $\rightarrow$ FAISS dense index (e.g. `IndexFlatIP`).

---

## 4. Local Lexical Search with Whoosh (BM25)
Instead of forcing FAISS to perform sparse retrieval, a standard engineering pattern is to build a dedicated lexical index using search libraries like **Whoosh** or Elasticsearch.

```python
# Minimal Whoosh BM25 over HTML docs
# pip install whoosh beautifulsoup4

from pathlib import Path
from datetime import datetime
from bs4 import BeautifulSoup
from whoosh import index
from whoosh.fields import Schema, ID, TEXT, NUMERIC
from whoosh.analysis import StemmingAnalyzer
from whoosh.qparser import QueryParser, MultifieldParser, OrGroup, AndGroup, PhrasePlugin, FuzzyTermPlugin
from whoosh.query import TermRange
import tempfile, shutil

# --- Load HTML -> (doc_id, file_name, content, created_at) ---
def load_docs(html_dir: Path):
    out = []
    for fp in sorted(html_dir.glob("*.html")):
        txt = BeautifulSoup(fp.read_text(encoding="utf-8", errors="ignore"), "html.parser").get_text(" ", strip=True)
        if txt:
            out.append((fp.stem, fp.name, txt, int(datetime.now().timestamp())))
    return out

# --- Build Whoosh index ---
def build_index(docs, idx_dir=None):
    schema = Schema(
        doc_id=ID(stored=True, unique=True),
        file_name=ID(stored=True),
        created_at=NUMERIC(stored=True, sortable=True),
        content=TEXT(stored=False, analyzer=StemmingAnalyzer())
    )
    idx_dir = Path(idx_dir or tempfile.mkdtemp(prefix="whoosh_"))
    if idx_dir.exists(): 
        shutil.rmtree(idx_dir, ignore_errors=True)
    idx_dir.mkdir(parents=True, exist_ok=True)
    
    ix = index.create_in(idx_dir, schema)
    w = ix.writer()
    for doc_id, fname, content, ts in docs:
        w.add_document(doc_id=doc_id, file_name=fname, created_at=ts, content=content)
    w.commit()
    return ix, idx_dir

# --- Search Methods ---
def search_keywords(ix, text, limit=5, conj="OR"):
    group = OrGroup if conj.upper()=="OR" else AndGroup
    qp = MultifieldParser(["content"], schema=ix.schema, group=group)
    qp.add_plugins([PhrasePlugin(), FuzzyTermPlugin()])
    q = qp.parse(text)
    with ix.searcher() as s:
        return [(h["doc_id"], h["file_name"], float(h.score)) for h in s.search(q, limit=limit)]

def search_phrase(ix, phrase, limit=5):
    qp = QueryParser("content", ix.schema)
    qp.add_plugins([PhrasePlugin()])
    q = qp.parse(f"\"{phrase}\"")
    with ix.searcher() as s:
        return [(h["doc_id"], h["file_name"], float(h.score)) for h in s.search(q, limit=limit)]

def search_time_filtered(ix, text, start_ts, end_ts, limit=5):
    qp = QueryParser("content", ix.schema)
    q = qp.parse(text)
    rng = TermRange("created_at", start_ts, end_ts, startexcl=False, endexcl=False)
    with ix.searcher() as s:
        return [(h["doc_id"], h["file_name"], float(h.score)) for h in s.search(q, filter=rng, limit=limit)]

# --- Update/Delete ---
def update_doc(ix, doc_id, file_name, new_text):
    w = ix.writer()
    w.delete_by_term("doc_id", doc_id)
    w.add_document(doc_id=doc_id, file_name=file_name, created_at=int(datetime.now().timestamp()), content=new_text)
    w.commit()

def delete_doc(ix, doc_id):
    w = ix.writer()
    w.delete_by_term("doc_id", doc_id)
    w.commit()
```

---

## 5. Managed Sparse Indexes in Pinecone
Unlike FAISS, Pinecone supports native **sparse-only** vector indexes where vectors contain explicit token indices and score values.

```python
from pathlib import Path
from bs4 import BeautifulSoup
from time import time
from sklearn.feature_extraction.text import TfidfVectorizer
from pinecone import Pinecone, ServerlessSpec

API_KEY = Path("api_key.txt").read_text().strip()
INDEX_NAME = "only-sparse-demo"
HTML_DIR = Path("D:/Sameer/descipr/webinars/vector database/html_documents")

# Load and Fit TF-IDF Vectorizer
files = sorted(HTML_DIR.glob("*.html"))
docs = []
for fp in files:
    txt = BeautifulSoup(fp.read_text(encoding="utf-8", errors="ignore"), "html.parser").get_text(" ", strip=True)
    if txt:
        docs.append({
            "id": fp.stem,
            "file_name": fp.name,
            "text": txt,
            "created_at": int(time())
        })

texts = [d["text"] for d in docs]
tfidf = TfidfVectorizer(max_features=100000, ngram_range=(1, 2))
X = tfidf.fit_transform(texts) # csr_matrix [n_docs, vocab_size]

def row_to_sparse_values(csr_row):
    # Convert a 1xV CSR row to Pinecone "sparse_values" dict {indices, values}
    coo = csr_row.tocoo()
    return {
        "indices": coo.col.tolist(),
        "values": [float(v) for v in coo.data.tolist()]
    }

# Create Pinecone Sparse-Only Index
pc = Pinecone(api_key=API_KEY)
if not pc.has_index(INDEX_NAME):
    pc.create_index(
        name=INDEX_NAME,
        vector_type="sparse", # sparse-only index
        metric="dotproduct",  # required for sparse indexes
        spec=ServerlessSpec(cloud="aws", region="us-east-1")
    )

desc = pc.describe_index(name=INDEX_NAME)
index = pc.Index(host=desc.host)

# Upsert Bounded Payloads
BATCH = 100
payload = []
for i, d in enumerate(docs):
    payload.append({
        "id": d["id"],
        "sparse_values": row_to_sparse_values(X[i]),
        "metadata": {
            "file_name": d["file_name"],
            "created_at": d["created_at"]
        }
    })
    if len(payload) == BATCH:
        index.upsert(vectors=payload)
        payload.clear()
if payload:
    index.upsert(vectors=payload)

# Query Sparse Index
def lexical_query(query_text: str, top_k: int = 5):
    q = tfidf.transform([query_text])
    sparse_q = row_to_sparse_values(q)
    res = index.query(
        sparse_vector=sparse_q,
        top_k=top_k,
        include_values=False,
        include_metadata=True
    )
    return [{
        "id": m["id"],
        "score": m["score"],
        "file_name": m["metadata"].get("file_name")
    } for m in res.get("matches", [])]
```

---

## 6. Advantages & Disadvantages of Sparse Indexes

### Advantages
* **Highly efficient for keyword-based search**: Works best when you have exact tokens, IDs, or search terms to look up.
* **Space-saving**: Storing only non-zero coordinates saves significant memory for naturally sparse features.
* **Interpretable search results**: Match explanations are straightforward because you know exactly which overlapping token caused the match.
* **Fast postings list traversal**: Can jump directly to relevant documents via term lists instead of comparing the query against all vectors.

### Disadvantages
1. **Poor performance for semantic similarity**: Does not capture semantic meaning beyond exact term matches — synonyms or paraphrased queries are missed.
2. **Abbreviation/Noise sensitivity**: Struggles when query inputs contain typos, abbreviations, or context-dependent syntax.
3. **Scaling issues with large vocabularies**: Inverted postings lists can blow up in size if the vocabulary size and term distributions are huge.
4. **Not suitable for multimodal data**: Cannot directly handle non-text embeddings (images, audio, video) without manual tokenized preprocessing.
