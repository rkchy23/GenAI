# Module 4: RAGAS Diagnostic & Troubleshooting Master Matrix

In this module, we provide a comprehensive **Diagnostic & Troubleshooting Master Matrix** mapping RAGAS evaluation signals directly to pipeline failure root causes, concrete tuning knobs, quick test protocols, and telemetry logging keys.

---

## 1. Diagnostic Decision Tree

```mermaid
graph TD
    Eval[Run RAGAS Evaluation] --> CheckRecall{"Context Recall < 0.70?"}
    CheckRecall -->|Yes| FixRetriever["Retriever Failure<br>- Raise top_k (8 -> 24)<br>- Enable Multi-Query Expansion<br>- Lower Hybrid Alpha (0.5 -> 0.3)"]
    CheckRecall -->|No| CheckPrecision{"Context Precision < 0.70?"}
    
    CheckPrecision -->|Yes| FixNoise["Over-Fetching / Noise<br>- Add Cross-Encoder Reranker<br>- Apply Metadata Filters<br>- Cap Max Per-Doc Passages = 2"]
    CheckPrecision -->|No| CheckFaithful{"Faithfulness < 0.75?"}
    
    CheckFaithful -->|Yes| FixHallucination["LLM Hallucination<br>- Add Refusal Prompt ('ONLY from CONTEXT')<br>- Lower LLM Temp <= 0.2<br>- Require Inline [S#] Citations"]
    CheckFaithful -->|No| CheckRelevancy{"Answer Relevancy < 0.80?"}
    
    CheckRelevancy -->|Yes| FixPrompt["Off-Topic Answer<br>- Add Query Reformulation<br>- Window Conversation History<br>- Enforce Strict Schema"]
    CheckRelevancy -->|No| PassSystem["System Healthy & Production Ready"]
```

---

## 2. Master Diagnostic Matrix

| Case & Symptom | Metric Signals | Likely Cause | Fix Layer | Concrete Tuning Moves | Quick Tests | Telemetry to Log |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Low Recall**<br>*(Missing key facts)* | Low Recall@K, Low RAGAS Context Recall | Retriever not covering corpus; $k$ too small; bad embeddings; tight filters. | **Retrieve** | Raise $k$ to 24–40; enable multi-query; hybrid $\alpha = 0.30–0.45$; widen recency filter. | Compare Recall@K with query expansion ON vs OFF. | Chosen $k$, $\alpha$, filter JSON, % dropped by filters. |
| **2. High Recall, Low Precision**<br>*(Lots of noisy chunks)* | High Context Recall, Low Context Precision | Over-fetching; fuzzy filters; no reranker. | **Prepare** | Add cross-encoder rerank (pool 40 $\rightarrow$ keep 8); tighten filters; cap per-doc passages = 2. | A/B test with Cross-Encoder ON vs OFF. | Cross-Encoder score distribution, kept vs dropped counts. |
| **3. High Recall & Precision, Low Correctness**<br>*(Facts present, answer wrong)* | Answer Correctness low; Faithfulness OK | Prompt lets model reason beyond context; temp too high. | **Prompt / Generate** | Lower temp $\le 0.2$; switch to compact-and-refine; add "answer ONLY from CONTEXT". | Freeze context, swap prompt only; compare correctness delta. | Prompt version hash, temp, token count, # claims cited. |
| **4. Low Faithfulness**<br>*(Hallucinations / uncited claims)* | Low Faithfulness ($\le 0.70$) | Generator fabricates; prompt vague; missing refusal line. | **Prompt / Guardrails** | Add refusal line; JSON schema for claims+citations; 2-pass repair loop. | Run repair pass once; expect $\ge +0.1$ faithfulness boost. | Repair triggered (yes/no), pre/post judge scores. |
| **5. Low Answer Relevancy**<br>*(Off-topic answers)* | Low Answer Relevancy; High Context Precision | Misread query; history leakage; prompt intent wrong. | **Prompt / Retrieve** | Add query reformulation step; trim conversation history window. | Run test with history cleared vs history windowed. | Reformulated query string, history window size. |
| **6. Low Context Utilization**<br>*(Model ignores context)* | Low Context Utilization; high token context | Redundant chunks; over-compression; poor ordering. | **Prepare** | Long-context reorder (lead with specific docs); dedup near-duplicates. | Compare utilization after long-context reordering. | Cited chunk positions, utilization %, dedup count. |
| **7. Wrong / Missing Citations**<br>*(Good answer, bad cites)* | Faithfulness borderline; citation mismatch | Passage IDs lost during summarization; chunk boundaries off. | **Prepare / Prompt** | Preserve `[DocID#Chunk]`; use SentenceWindow node parser. | Switch to SentenceWindow parser; check number retention. | % answers with valid doc/offset citations. |
| **8. Over-Compression**<br>*(Numbers / units clipped)* | Answer Correctness falls only on numeric Qs | Compressor too aggressive on numerical data. | **Prepare** | Disable compression for numeric query class; keep raw 8–10 chunks. | Classify queries; compare numeric subset accuracy. | Query class decision, compressor ON/OFF flag. |
| **9. Filters Silence Results**<br>*("I don't know" too often)* | Very low candidate count | Metadata filter too tight or incorrect format. | **Retrieve** | Log candidate count pre-filter; relax filters sequentially; add fallback. | Simulate retrieval with metadata filters removed. | Pre/post filter candidate counts, filter keys. |
| **10. Embedding Drift**<br>*(Recall regresses after build)* | Score drop vs previous index build | Mixed embedding models or changed dimensions. | **Ingest / Indexing** | Pin embedding model version; store `embed_model_id` in metadata. | A/B compare old vs new index on held-out test set. | Index version, embed model ID, mean similarity shift. |
| **11. Latency Spike**<br>*(p95 > budget)* | p95 latency breach | $k$ too high; cross-encoder + compression on main thread. | **System Knobs** | Branch cheap path for narrow Qs; cap Cross-Encoder pool to 20; async streaming. | Flag narrow queries via heuristics; compare p95 latency. | Path taken (fast/slow), stage timing breakdown. |
