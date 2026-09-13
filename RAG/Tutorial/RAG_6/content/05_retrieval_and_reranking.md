# Module 5: Hybrid Search & Re-Ranking in LangChain

In this module, we explore candidate retrieval configurations, balancing semantic semantic search (dense retrieval) and keyword search (sparse BM25 retrieval), blending them using hybrid parameters, and running a neural Cross-Encoder model to re-rank outputs.

---

## 1. Hybrid Retrieval & Re-ranking Flow (Block Diagram)

Below is the module-wise block diagram of a two-stage hybrid RAG retriever:

```mermaid
graph TD
    UserQuery["User Query"] --> DenseQuery["1a. Dense Vector Match<br>(Pinecone similarity search)"]
    UserQuery --> SparseQuery["1b. Sparse Lexical Match<br>(BM25 search)"]
    
    %% Fusion
    DenseQuery -->|Candidate list 1| Fusion{"2. Ensemble Fusion Module<br>(Weighted sum using alpha)"}
    SparseQuery -->|Candidate list 2| Fusion
    
    %% Reranker
    Fusion -->|Merged top-k candidates| Reranker{"3. Reranker Module<br>(Cross-Encoder ms-marco)"}
    Reranker -->|Re-score pairs query + chunk| TopN["4. Refined Top-N Context"]
    TopN --> LLM["Generation Stage"]
```

---

## 2. In-Depth Components

### 2.1 Dense Retrieval
Dense retrieval utilizes vector embeddings to match the query against the context semantically. It excels at conceptual matching but lacks precision for exact keys like serial codes, years, or temperatures.

```python
# similarity search via vectorstore
docs = vectorstore.similarity_search("What is Ashwagandha coffee?")
```

### 2.2 Sparse Retrieval
Sparse retrieval matches exact keywords (lexical matching). It uses term frequencies (BM25 or TF-IDF) and is crucial for recovering exact numbers, percentages, or ratios (e.g. "ratio 1:2").

```python
# LangChain BM25 instantiation over docs list
from langchain_community.retrievers import BM25Retriever
sparse_retriever = BM25Retriever.from_documents(chunks)
```

### 2.3 Hybrid Search
Hybrid search combines dense and sparse signals. The `alpha` parameter balances the two retrieval styles:
- `alpha = 0.0`: Switch to purely dense vector retrieval.
- `alpha = 1.0`: Rely purely on sparse keyword retrieval.
- `0.0 < alpha < 1.0`: Weighted blend of both signals.

```python
# Example demonstrating LangChain Pinecone Hybrid Search setup
from langchain_community.retrievers import PineconeHybridSearchRetriever
import pinecone

# Pinecone hybrid initializer
# (Requires setup of dense and sparse indexes)
```

### 2.4 Cross-Encoder Re-Ranking
A Cross-Encoder model processes the query and each retrieved candidate document together, scoring their joint relationship. Because this is computationally heavy, it is run as a second stage over a smaller candidate list (e.g. top-20) to filter them down to a refined set of top-8 results.

```python
# pip install sentence-transformers
from sentence_transformers import CrossEncoder

# MS-MARCO CrossEncoder initialization
ce_model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-2-v2")

def rerank_candidates(query: str, retrieved_docs, top_n: int = 8):
    pairs = [(query, doc.page_content) for doc in retrieved_docs]
    scores = ce_model.predict(pairs)
    
    # Sort candidates by Cross-Encoder relevance score
    ranked_docs = sorted(zip(retrieved_docs, scores), key=lambda x: x[1], reverse=True)[:top_n]
    return [doc for doc, score in ranked_docs]
```

---

## 3. Implementation Example

Below is the code demonstrating candidate retrieval, baseline checks, and re-ranking:

```python
# Setup candidates retrieval
def get_candidates(query: str, retriever, k: int = 25) -> list:
    retriever.top_k = k
    return retriever.get_relevant_documents(query)

# Run re-ranking pipeline
query_str = "Ashwagandha coffee benefits"
candidates = get_candidates(query_str, base_retriever, k=25)
refined_context = rerank_candidates(query_str, candidates, top_n=8)

print(f"Retrieved {len(candidates)} candidates. Re-ranked down to {len(refined_context)} items.")
```
