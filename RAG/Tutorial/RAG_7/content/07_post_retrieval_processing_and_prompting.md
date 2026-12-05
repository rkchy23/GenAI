# Module 7: Post-Retrieval Processing & Grounded Prompting

In this module, we explore **Post-Retrieval Processing** (reranking, deduplication, compression, context budgeting) and **Grounded Prompt Engineering** to build production-grade, hallucination-resistant RAG applications.

---

## 1. Post-Retrieval Node Processing Pipeline

Fetching top-$k$ nodes from a vector store is only the first step. Raw nodes often contain irrelevant paragraphs, duplicates, or exceed LLM context windows. LlamaIndex uses **Node Post-Processors** to refine candidates before prompt assembly.

```mermaid
graph TD
    RawNodes["Raw Vector Hits<br>(k=20 Nodes)"] --> Rerank{"1. SentenceTransformerRerank<br>(Cross-Encoder Rescoring)"}
    Rerank -->|Top 8 Ranked| Dedup{"2. SimilarityPostprocessor<br>(Drop duplicates > 0.90 similarity)"}
    Dedup -->|Unique Nodes| Compress{"3. LLMChainExtractor<br>(Compress & extract relevant spans)"}
    Compress -->|Refined Spans| Budget{"4. Context Budgeting<br>(Token / Character Limit Packing)"}
    Budget -->|Fits Window| Prompt["Assemble Final Prompt"]
```

### 1. Cross-Encoder Re-Ranking
Bi-encoders (embedding search) are fast but approximate. Cross-encoders score `(query, document)` pairs simultaneously, yielding significantly higher precision.

```python
from llama_index.core.postprocessor import SentenceTransformerRerank

reranker = SentenceTransformerRerank(
    model="cross-encoder/ms-marco-MiniLM-L-6-v2",
    top_n=5  # Rescores top-20 candidates and retains the 5 best
)
```

### 2. Similarity Deduplication
Removes near-identical document chunks from the candidate pool:

```python
from llama_index.core.postprocessor import SimilarityPostprocessor

dedup = SimilarityPostprocessor(similarity_cutoff=0.90)
```

---

## 2. Production Control Pipeline

The following Python function demonstrates a complete post-retrieval pipeline combining retrieval, cross-encoder reranking, deduplication, LLM span compression, token budgeting, and single-shot synthesis:

```python
import os
from llama_index.core import Settings, VectorStoreIndex
from llama_index.core.postprocessor import SentenceTransformerRerank, SimilarityPostprocessor

def answer_with_controls(index: VectorStoreIndex, question: str, char_budget: int = 3500) -> str:
    # 1. Base Retrieval
    retriever = index.as_retriever(similarity_top_k=20)
    nodes = retriever.retrieve(question)

    # 2. Cross-Encoder Reranking
    reranker = SentenceTransformerRerank(model="cross-encoder/ms-marco-MiniLM-L-6-v2", top_n=6)
    nodes = reranker.postprocess_nodes(nodes, query_str=question)

    # 3. Deduplication
    dedup = SimilarityPostprocessor(similarity_cutoff=0.90)
    nodes = dedup.postprocess_nodes(nodes)

    # 4. Context Budget Packing
    context_parts, total_chars = [], 0
    for n in nodes:
        snippet = n.node.get_content()
        if total_chars + len(snippet) > char_budget:
            snippet = snippet[: max(0, char_budget - total_chars)]
        if snippet:
            context_parts.append(snippet)
            total_chars += len(snippet)
        if total_chars >= char_budget:
            break

    context_str = "\n\n---\n\n".join(context_parts)

    # 5. One-Shot Synthesis Prompt
    prompt = f"""Use ONLY the CONTEXT below. If answer is missing, output: "No support in retrieved context."

CONTEXT:
{context_str}

QUESTION:
{question}
"""
    return Settings.llm.complete(prompt).text
```

---

## 3. Grounded Prompt Templating & Inline Citations

To prevent hallucinations and support UI verifiable sources, LlamaIndex allows injecting enumerated source tags (`[S1]`, `[S2]`) directly into system prompts.

```mermaid
graph TD
    Nodes[Retrieved Nodes] --> Map["Build Source Map:<br>[S1] -> 'coffee_doc.pdf' (p. 3)<br>[S2] -> 'brewing_guide.pdf' (p. 10)"]
    Map --> Assembly["Stitch Context:<br>[S1] Turmeric coffee rules...<br>[S2] Ideal temperature 92C..."]
    Assembly --> LLMCall{"Call LLM with Rules:<br>1. Use ONLY Context<br>2. Add [S#] citations<br>3. Fallback string if missing"}
    LLMCall --> UIOutput["UI Output: Grounded Answer + Interactive Source Mapping JSON"]
```

### Response Modes in LlamaIndex Synthesis
1. `compact` **(Recommended)**: Concatenates context into a single prompt pass. Fast and cost-effective.
2. `refine`: Iterates sequentially over nodes, asking the LLM to update a draft answer as new evidence arrives.
3. `tree_summarize`: Recursively summarizes node pairs to handle large context sets.

### Python Grounded Citation Function
```python
def ask_with_citations(index: VectorStoreIndex, question: str):
    nodes = index.as_retriever(similarity_top_k=5).retrieve(question)
    
    parts, sources_map = [], {}
    for i, hit in enumerate(nodes, start=1):
        tag = f"S{i}"
        meta = hit.node.metadata or {}
        heading = meta.get("heading") or "Untitled Section"
        source  = meta.get("file_path") or meta.get("url") or "N/A"
        snippet = hit.node.get_content()[:800]
        
        parts.append(f"[{tag}] {heading}\n{snippet}")
        sources_map[tag] = {"heading": heading, "source": source}
        
    context_str = "\n\n---\n\n".join(parts)
    
    prompt = f"""You are a specialized RAG assistant.

RULES:
- Use ONLY the CONTEXT below.
- If unsupported, output exactly: "No support in retrieved context."
- Append inline citations like [S1], [S2] after claims.

QUESTION:
{question}

CONTEXT:
{context_str}
"""
    answer = Settings.llm.complete(prompt).text.strip()
    return answer, sources_map
```
