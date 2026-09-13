# Module 6: Context Preparation & Token Budgeting

In this module, we explore context preparation. Trimming, filtering, and reordering retrieved candidate passages ensures that the LLM receives clean, diverse, and context-budgeted information.

---

## 1. Context Preparation Pipeline

Below is the execution flowchart showing how raw retrieved candidates are processed before prompt construction:

```mermaid
graph TD
    RawHits["Raw Retrieved Candidates<br>(k=40 from Vector DB)"] --> Dedup{"1. Redundancy Filter Module<br>(EmbeddingsRedundantFilter)"}
    
    %% Filter logic
    Dedup -->|Remove near-duplicates| Compress{"2. Contextual Compressor Module<br>(LLMChainExtractor)"}
    Compress -->|Extract query-relevant spans| Reorder{"3. Long-Context Reorder Module<br>(LongContextReorder)"}
    
    %% Budgeting
    Reorder -->|Optimized doc order| Budget{"4. Token Budgeting Module<br>(tiktoken counting)"}
    Budget -->|Accumulated context fits budget| Prompt["Prompt Assembly Stage"]
    Budget -->|Budget exceeded| Trim["Trim trailing documents"]
```

---

## 2. In-Depth Components

### 2.1 Score Normalization & Fusion
When merging candidates retrieved via different algorithms (e.g. dense similarity and BM25), raw scores cannot be directly compared because they use different mathematical distributions. LangChain's `EnsembleRetriever` automates this by normalizing all inputs to a `[0,1]` scale before applying weighted fusion.

### 2.2 Contextual Compression
`ContextualCompressionRetriever` uses an LLM to scan retrieved chunks and extract only the sentences or paragraphs directly relevant to the query. This removes boilerplate text and reduces the token size of the context block.

```python
from langchain.retrievers import ContextualCompressionRetriever
from langchain.retrievers.document_compressors import LLMChainExtractor

# Wrap base dense retriever with an LLM compressor
extractor = LLMChainExtractor.from_llm(llm)
compression_retriever = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=extractor
)
```

### 2.3 Deduplication & Diversity Control
- **`EmbeddingsRedundantFilter`**: Embeds document contents and drops near-duplicate chunks based on cosine similarity thresholds.
- **Maximal Marginal Relevance (MMR)**: Instead of fetching the absolute most similar chunks, MMR selects items that are highly relevant to the query but dissimilar to already selected chunks, ensuring broad coverage of different topics.

```python
from langchain_community.document_transformers import EmbeddingsRedundantFilter

# Drops chunks with embedding similarities > 92%
redundant_filter = EmbeddingsRedundantFilter(embeddings=embeddings, similarity_threshold=0.92)
```

```python
# MMR retrieval setup in LangChain
mmr_retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 8,
        "fetch_k": 40,
        "lambda_mult": 0.5  # 0.0 = max diversity, 1.0 = max similarity
    }
)
```

### 2.4 Context Length Budgeting
To prevent prompt token limits from being exceeded, we count context tokens using `tiktoken` (or a character-ratio fallback) and pack documents greedily until the target token budget is reached.

```python
from langchain_community.document_transformers import LongContextReorder
from langchain.retrievers.document_compressors import DocumentCompressorPipeline

# Build context pipeline: Dedup -> Reorder
pipeline_compressor = DocumentCompressorPipeline(
    transformers=[redundant_filter, LongContextReorder()]
)

ccr = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=pipeline_compressor
)

# Token budgeting helper
try:
    import tiktoken
    enc = tiktoken.get_encoding("cl100k_base")
    def count_tokens(text: str) -> int:
        return len(enc.encode(text or ""))
except ImportError:
    def count_tokens(text: str) -> int:
        return max(1, len(text or "") // 4)

def enforce_context_budget(documents, max_tokens: int = 1200):
    total_tokens, accepted_docs = 0, []
    for d in documents:
        n = count_tokens(d.page_content)
        if total_tokens + n > max_tokens:
            break
        accepted_docs.append(d)
        total_tokens += n
    return accepted_docs, total_tokens
```
