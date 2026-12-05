# Module 10: Reliability Fallbacks & Output Guardrails

In this final module, we examine **Reliability Fallbacks** (handling empty hits and stale indices) and **Output Guardrails** (enforcing structural safety and citation compliance).

---

## 1. Reliability & Fallback Architecture

In real-world RAG deployments, retrievers occasionally return zero hits or stale information. Reliability mechanisms guarantee that the application degrades gracefully rather than silently failing.

```mermaid
graph TD
    UserQ[User Question] --> PrimaryRet["Primary Retriever Search<br>(Pinecone Hot Index)"]
    PrimaryRet --> CheckHits{"Hits Returned?"}
    
    CheckHits -->|Hits > 0| GroundCheck{"Freshness Check<br>(Timestamp >= Cutoff)"}
    CheckHits -->|Zero Hits| EmptyFallback["Empty-Hit Fallback Ladder<br>1. Drop metadata filters<br>2. Multi-Query expansion<br>3. Secondary BM25 search"]

    GroundCheck -->|Fresh| Guardrail["Output Guardrail Engine<br>(Citation Check & Schema Validator)"]
    GroundCheck -->|Stale Index| WebFallback["Stale Index Fallback<br>Route to External API / Web Search"]

    EmptyFallback --> CheckHits2{"Secondary Hits > 0?"}
    CheckHits2 -->|Yes| Guardrail
    CheckHits2 -->|No| Refusal["Deliver Safe Refusal:<br>'No relevant documents found.'"]

    WebFallback & Guardrail --> FinalOutput[Deliver Validated Answer]
```

---

## 2. Empty-Hit & Stale Index Fallback Strategies

### 1. Empty-Hit Fallback Ladder
* **Query Relaxation**: Automatically strip strict metadata filters (e.g., remove specific date range) and re-query.
* **Retriever Chaining**: Fallback from dense vector search to sparse BM25 lexical search via `EnsembleRetriever`.
* **Out-of-Domain Refusal**: If candidate search yields zero hits after relaxation, return a clean refusal string: *"No supporting documents were found in the knowledge base."*

### 2. Stale Index Fallback
* **Freshness Verification**: Evaluate document timestamps (`metadata["ts"] < cutoff`).
* **Web / API Failover**: If the user query requests recent information ("latest price", "today's update") and index timestamps are stale, route the query to an external search tool (`TavilySearchRetriever`).

---

## 3. Output Guardrails & Safety Filters

Output Guardrails inspect generated responses before delivery:

1. **Citation Verification**: Regex parser verifies that claims include valid inline citations (`[S1]`, `[S2]`) matching retrieved document IDs.
2. **Schema Validation**: Uses `PydanticOutputParser` or `JsonOutputParser` to enforce strict response key structures.
3. **Adaptive Repair Pass**: If a response fails citation validation, trigger a single repair pass prompting the LLM to add citations or remove unsupported claims.

---

## 4. Summary: The Production RAG System Triad

A production-grade RAG application integrates three core tiers:

$$\text{Production RAG System} = \text{System Knobs (Toolbox)} + \text{RAGAS Dashboard} + \text{Guardrails \& Fallbacks}$$

```mermaid
mindmap
  root((Production RAG System))
    System Knobs
      Retrievers & Hybrids
      Cross-Encoder Rerankers
      Context Budgeting Packers
      Query Routers & Planners
    RAGAS Dashboard
      Offline Metrics Context Recall & Precision
      Online Metrics Faithfulness & Relevancy
      Auto-Tuning Feedback Loops
    Guardrails & Safety Nets
      Empty-Hit Fallback Ladder
      Stale Index Web Failover
      Citation Regex Verification
      Strict Refusal Templates
```

1. **System Knobs**: The retrievers, rerankers, splitters, and prompts that govern dataflow.
2. **RAGAS Dashboard**: The telemetry dashboard measuring Faithfulness, Relevancy, Context Recall, and Precision.
3. **Guardrails & Fallbacks**: The safety net ensuring the system never hallucinates, leaks cross-tenant data, or fails ungracefully.
