# Master Guide: Advanced RAG Topics & RAGAS Evaluation

Welcome to the comprehensive master guide for **Advanced RAG System Architecture and RAGAS Evaluation**. This guide consolidates all 10 submodules, complete with Mermaid flowcharts, diagnostic master tables, Python code implementations, and direct file links.

---

## Table of Contents

- [Module 1: Introduction to RAG Evaluations & RAGAS](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/01_introduction_to_rag_evaluations_and_ragas.md)
- [Module 2: Offline Evaluation Metrics & Ground Truth](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/02_offline_evaluation_metrics.md)
- [Module 3: Online Evaluation Metrics & Runtime Guardrails](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/03_online_evaluation_metrics_and_guardrails.md)
- [Module 4: RAGAS Diagnostic & Troubleshooting Master Matrix](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/04_ragas_evaluation_diagnostic_matrix.md)
- [Module 5: Auto-Improvement Loops with RAGAS](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/05_auto_improvement_loops.md)
- [Module 6: RAG System Architecture & Decision Tradeoffs](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/06_rag_system_architecture_and_decision_tradeoffs.md)
- [Module 7: Advanced System Scenarios: Corrective, Adaptive & Memory RAG](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/07_advanced_system_scenarios_corrective_adaptive_memory.md)
- [Module 8: Scaling RAG: Sharding, Partitioning & Multi-Tier Routing](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/08_scaling_rag_sharding_and_partitioning.md)
- [Module 9: Throughput, Latency & Cost Optimization](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/09_throughput_latency_and_cost_optimization.md)
- [Module 10: Reliability Fallbacks & Output Guardrails](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_8/content/10_reliability_fallbacks_and_output_guardrails.md)

---

## Module 1: Introduction to RAG Evaluations & RAGAS

Traditional IR metrics (Recall@K, Precision@K) stop at the retriever phase. RAGAS evaluates the triad of User Query, Retrieved Context, and Generated Answer together.

```mermaid
graph LR
    UserQuery["1. User Query"] <-->|Answer Relevancy| GeneratedAnswer["2. Generated Answer"]
    GeneratedAnswer <-->|Faithfulness| RetrievedContext["3. Retrieved Context"]
    RetrievedContext <-->|Context Recall & Precision| UserQuery
```

---

## Module 2: Offline Evaluation Metrics & Ground Truth

Evaluates systems against annotated ground-truth gold standard datasets:
* **Context Recall**: Did retrieved chunks contain all facts in the reference answer?
* **Context Precision**: Ratio of relevant retrieved chunks to total fetched context.
* **Answer Correctness**: Semantic equivalence between model answer and reference answer.

---

## Module 3: Online Evaluation Metrics & Runtime Guardrails

Evaluates live production traffic where reference ground truth is unavailable:
* **Faithfulness**: Verifies line-by-line statement support against context (Target $\ge 0.75$).
* **Answer Relevancy**: Verifies that the answer directly addresses the query (Target $\ge 0.80$).

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant App as RAG System
    participant Judge as RAGAS Online Judge

    User->>App: Input Question
    App->>App: Retrieve Context & Generate Answer
    App->>Judge: Score Faithfulness
    alt Score >= 0.75
        Judge-->>User: Deliver Grounded Answer
    else Score < 0.75
        Judge-->>App: Trigger Self-Corrective Repair Loop
    end
```

---

## Module 4: RAGAS Diagnostic & Troubleshooting Master Matrix

Maps evaluation signals to concrete tuning actions:

| Metric Failure | Likely Cause | Primary Fix Move |
| :--- | :--- | :--- |
| **Low Context Recall** | Retriever depth $k$ too small; bad embeddings. | Raise $k$ to 24–40; lower hybrid $\alpha$ towards dense matching. |
| **Low Context Precision** | Over-fetching noise; no reranker. | Add cross-encoder reranker; cap per-doc passages = 2. |
| **Low Faithfulness** | LLM hallucination; missing refusal line. | Lower LLM temp $\le 0.2$; add refusal rule ("ONLY from CONTEXT"). |
| **Low Answer Relevancy** | Query misread; history leakage. | Add query reformulation step; trim conversation history window. |

---

## Module 5: Auto-Improvement Loops with RAGAS

Builds automated self-healing hyperparameter optimization grid search loops prioritizing candidate rank key: $(\text{Faithfulness}, \text{Answer Relevancy}, \text{Context Recall})$.

---

## Module 6: RAG System Architecture & Decision Tradeoffs

Shift from static RAG Skeletons (fixed recipe) to dynamic RAG Systems (adaptive chef) balancing the 5 decision axes: Latency vs. Accuracy, Open vs. Narrow Domain, Ground-Truth Availability, Failure Tolerance, and Freshness.

---

## Module 7: Advanced System Scenarios (Corrective, Adaptive & Memory RAG)

- **Corrective RAG**: Policy/FAQ assistant with zero hallucination tolerance and fallback to "I don't know".
- **Adaptive RAG**: Intent planner dispatching broad queries to high-$k$ MMR pipelines and numeric queries to raw chunk pipelines.
- **Memory-RAG**: Dual retrieval separating User Memory preferences from Document Knowledge context.

---

## Module 8: Scaling RAG: Sharding & Partitioning

Scales corpora across Tenant (Namespaces), Topic (`recipes` vs `equipment`), and Time (`hot` vs `cold`) partitions using multi-tier fallback routing ladders.

---

## Module 9: Throughput, Latency & Cost Optimization

Reduces $p95$ latency via non-blocking async token streaming (`astream`) paired with background telemetry queueing (`asyncio.Queue`).

```mermaid
graph TD
    UserQ[User Request] --> Stream[Async Token Streaming]
    Stream -->|Token Ticks| UI[User sees response at 0.3s]
    Stream -->|Buffer Tokens| Queue[Async Telemetry Queue]
    Queue -->|Background Task| Sink[Background Logging & RAGAS Eval]
```

---

## Module 10: Reliability Fallbacks & Output Guardrails

Integrates Empty-Hit Fallback ladders, Stale Index Web failovers, and Citation Regex verification to form the complete production safety net:

$$\text{Production RAG System} = \text{System Knobs} + \text{RAGAS Dashboard} + \text{Guardrails \& Fallbacks}$$
