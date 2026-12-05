# Module 3: Index Layer & Storage Backends

In this module, we examine the **Index Layer**—the architectural foundation in LlamaIndex that decouples data storage backends from query interfaces and provides multiple index views over document corpora.

---

## 1. Storage Backend Decoupling

The Index Layer acts as a unified adapter interface over external vector databases and storage backends. Whether your data lives in **Pinecone**, **FAISS**, **Qdrant**, **Postgres/pgvector**, or **In-Memory arrays**, the index layer exposes a consistent Python API.

```mermaid
graph TD
    subgraph Storage Backends [Backend Storage Tier]
        Pinecone[Pinecone Vector Store]
        FAISS[FAISS Local Index]
        Qdrant[Qdrant DB]
        Postgres[Postgres / pgvector]
        InMem[In-Memory Store]
    end

    subgraph LlamaIndex Adapters [Unified Index Layer]
        PAdapter[PineconeVectorStore Adapter]
        FAdapter[SimpleVectorStore Adapter]
    end

    subgraph Index Views [LlamaIndex Core Indexes]
        VIndex[VectorStoreIndex]
        SIndex[SummaryIndex]
        KIndex[KeywordTableIndex]
        TIndex[TreeIndex]
    end

    Pinecone --> PAdapter --> VIndex
    InMem --> FAdapter --> SIndex & KIndex & TIndex
```

---

## 2. The 4 Core Index Types

LlamaIndex provides 4 primary index implementations to serve distinct query patterns:

```mermaid
graph LR
    Sub1["VectorStoreIndex"] -->|Semantic Match| Dense["Dense Similarity (Cosine/Dot)"]
    Sub2["SummaryIndex"] -->|Global Overviews| Sums["Doc & Section Summaries"]
    Sub3["KeywordTableIndex"] -->|Exact Term Hits| Table["Keyword -> Node Mapping"]
    Sub4["TreeIndex"] -->|Top-Down Zoom| Tree["Hierarchical Parent-Child Tree"]
```

### 1. VectorStoreIndex
* **Purpose**: Performs dense semantic similarity search over text chunk embeddings.
* **Best For**: Factual Q&A, conceptual queries ("What drink helps with digestion?").

### 2. SummaryIndex
* **Purpose**: Stores pre-computed summaries for each document or section rather than micro-chunks.
* **Best For**: High-level synthesis ("Summarize the main themes of this 200-page policy document").

### 3. KeywordTableIndex
* **Purpose**: Extracts key terms and headings into an inverted index table.
* **Best For**: Exact keyword filtering, proper noun lookups, SKU matches.

#### Keyword Table Index vs. BM25 Comparison

| Feature | Keyword Table Index (LlamaIndex) | BM25 Lexical Search |
| :--- | :--- | :--- |
| **Indexing Method** | Keyword $\rightarrow$ Node inverted map. | Term Frequency–Inverse Document Frequency (TF-IDF) + length normalization. |
| **Scoring & Ranking** | Unranked match set. | Highly refined mathematical relevance scoring. |
| **Term Weighting** | Uniform weight per keyword. | Rare terms weighted higher than frequent words. |
| **Corpus Scale** | Best for small-to-medium corpora. | Scalable to millions of documents. |
| **Integration** | Built-in LlamaIndex native object. | Integrated via external retriever wrappers. |

### 4. TreeIndex
* **Purpose**: Builds a hierarchical tree where root nodes contain overall summaries, child nodes contain section overviews, and leaf nodes contain raw paragraphs.
* **Best For**: Top-down navigation over complex manuals and textbooks.

```mermaid
graph TD
    RootNode["Root Node: Book Summary"]
    Ch1["Chapter 1 Summary"] --> Leaf11["Para 1.1"] & Leaf12["Para 1.2"]
    Ch2["Chapter 2 Summary"] --> Leaf21["Para 2.1"] & Leaf22["Para 2.2"]
    RootNode --> Ch1 & Ch2
```

---

## 3. Python Implementation: Building Multi-Index Pipelines

The following code demonstrates building all four index types from a set of documents:

```python
import os
from llama_index.core import (
    SimpleDirectoryReader,
    Settings,
    VectorStoreIndex,
    SummaryIndex,
    KeywordTableIndex,
    TreeIndex,
)
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.llms.google_genai import GoogleGenAI

# 1. Configure Embeddings & LLM Settings
Settings.embed_model = GoogleGenAIEmbedding(
    model_name="models/text-embedding-004",
    api_key=os.environ["GEMINI_API_KEY"]
)
Settings.llm = GoogleGenAI(
    model="gemini-1.5-flash",
    api_key=os.environ["GEMINI_API_KEY"]
)

# 2. Ingest Documents
docs = SimpleDirectoryReader(input_dir="./coffee_docs", required_exts=[".pdf"]).load_data()

# 3. Build Parallel Indexes
vector_idx = VectorStoreIndex.from_documents(docs)
summary_idx = SummaryIndex.from_documents(docs)
keyword_idx = KeywordTableIndex.from_documents(docs)
tree_idx    = TreeIndex.from_documents(docs)

# 4. Instantiate Query Engines for Each Lens
summary_qe = summary_idx.as_query_engine(llm=Settings.llm)
keyword_qe = keyword_idx.as_query_engine(llm=Settings.llm)
tree_qe    = tree_idx.as_query_engine(llm=Settings.llm)

print("Summary Query:", summary_qe.query("Give a 3-bullet summary of the documents."))
print("Keyword Query:", keyword_qe.query("Find mentions of 'Ashwagandha'."))
print("Tree Query:", tree_qe.query("Explain recommended brewing temperatures."))
```
