# Module 5: Query Layer & Retrieval Strategies

In this module, we examine the **Query Layer**—the orchestrator in LlamaIndex that acts like an expert librarian. We analyze retrieval strategies, metadata filtering, and query transformation techniques such as Multi-Query expansion and Self-Query filter extraction.

---

## 1. Query Layer Architecture

The Query Layer sits between raw user input and document indices. Rather than requiring manual glue code, LlamaIndex provides high-level **Query Engines** that combine retrievers, query transformers, and response synthesizers.

```mermaid
graph TD
    UserQuery["User Input Query"] --> Transform["Query Transformation Module<br>(MultiQuery / SelfQuery / Decomposition)"]
    Transform --> Retriever["Retriever Module<br>(Vector / Keyword / Hybrid)"]
    Retriever --> Docs[Retrieved Candidate Nodes]
    Docs --> PostProc["Post-Processing Module<br>(Rerank / Dedup / Compress)"]
    PostProc --> Synth["Response Synthesizer<br>(Text QA / Refine / Compact)"]
    Synth --> Answer[Final Grounded Answer]
```

---

## 2. Advanced Retrieval Strategies

### 1. Hybrid Search with `QueryFusionRetriever`
Hybrid search blends dense vector retrieval (semantic understanding) with sparse keyword retrieval (exact term matching). `QueryFusionRetriever` executes both retrievers and merges candidates using **Reciprocal Rank Fusion (RRF)**.

```mermaid
graph TD
    Q[User Query] --> DenseRet[Dense Retriever<br>VectorStoreIndex]
    Q --> SparseRet[Sparse Retriever<br>KeywordTableIndex]
    DenseRet -->|Top-5 Candidates| Fusion{"QueryFusionRetriever<br>(Reciprocal Rank Fusion)"}
    SparseRet -->|Top-5 Candidates| Fusion
    Fusion -->|Merged & Ranked Top-5| Synth[Response Synthesizer]
```

#### Python Implementation: Hybrid Fusion Query Engine
```python
import os
from pinecone import Pinecone
from llama_index.core import Settings, VectorStoreIndex, KeywordTableIndex, SimpleDirectoryReader, get_response_synthesizer
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.core.retrievers import QueryFusionRetriever
from llama_index.core.query_engine import RetrieverQueryEngine

# 1. Setup Keyword Index (PDFs) & Vector Store Index (Pinecone)
docs = SimpleDirectoryReader("./coffee_docs", required_exts=[".pdf"]).load_data()
kw_idx = KeywordTableIndex.from_documents(docs)

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
vstore = PineconeVectorStore(pinecone_index=pc.Index("coffee-hybrid"), text_key="text")
sem_idx = VectorStoreIndex.from_vector_store(vstore)

# 2. Build Retrievers
sem_ret = sem_idx.as_retriever(similarity_top_k=5)
kw_ret  = kw_idx.as_retriever(similarity_top_k=5)

# 3. Fuse Retrievers via Reciprocal Rank Fusion
hybrid_retriever = QueryFusionRetriever(
    retrievers=[sem_ret, kw_ret],
    similarity_top_k=5,
    mode="reciprocal_rerank",
    num_queries=1,  # Single query fusion
    use_async=False
)

# 4. Construct Query Engine
synth = get_response_synthesizer(llm=Settings.llm, response_mode="compact")
query_engine = RetrieverQueryEngine.from_args(retriever=hybrid_retriever, response_synthesizer=synth)

print(query_engine.query("Find entries mentioning Ashwagandha in headings."))
```

---

## 3. Query Transformations

Query transformation modifies natural language queries before index retrieval to boost recall and precision.

```mermaid
graph TD
    UserQ["User Question: 'Turmeric coffee benefits'"] --> Router{"Transformation Router"}
    Router -->|Paraphrasing| MQ["1. Multi-Query Expansion<br>(Generates 3 variations)"]
    Router -->|Metadata Extraction| SQ["2. Self-Query Filter<br>(Extracts heading='Recipes')"]
    Router -->|Decomposition| Decomp["3. Sub-Question Decomposition<br>(Splits complex queries)"]
    MQ & SQ & Decomp --> Index[("Vector / Keyword Index")]
```

### 1. Multi-Query Expansion
Generates multiple paraphrased variations of the user's question, queries the vector index with each variation, and deduplicates the merged result set.

```python
fused_retriever = QueryFusionRetriever(
    retrievers=[sem_ret],
    similarity_top_k=5,
    mode="reciprocal_rerank",
    num_queries=4,  # Generates 3 LLM paraphrases + original query
    use_async=False
)
```

### 2. Self-Query Metadata Filtering
Extracts metadata conditions directly from natural language questions to perform filtered vector retrieval:

```python
from llama_index.core.vector_stores.types import MetadataFilters, ExactMatchFilter

def search_by_heading(question: str):
    # LLM extracts the heading filter target
    prompt = f"Extract doc heading in 2-3 words from question:\n{question}"
    heading_val = Settings.llm.complete(prompt).text.strip()

    filters = MetadataFilters(filters=[ExactMatchFilter(key="heading", value=heading_val)])
    retriever = sem_idx.as_retriever(similarity_top_k=5, filters=filters)
    
    qe = RetrieverQueryEngine.from_args(retriever=retriever, response_synthesizer=synth)
    return qe.query(question)
```
