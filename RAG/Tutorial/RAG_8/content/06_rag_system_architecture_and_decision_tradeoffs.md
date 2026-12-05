# Module 6: RAG System Architecture & Decision Tradeoffs

In this module, we explore the shift from a static **RAG Skeleton** to a dynamic **RAG System**, analyze the 5 core system decision axes, and review the knobs governing each phase of the architecture.

---

## 1. Skeleton vs. System Paradigm

* **RAG Skeleton (Static Recipe)**: A fixed linear pipeline of components. Executes identical steps and static parameters ($k=8, \alpha=0.5$) for every query regardless of complexity or domain risk.
* **RAG System (Adaptive Chef)**: A dynamic architecture that evaluates query intent, adjusts retrieval depth, enforces runtime guardrails, and triggers self-corrective repairs or safe refusals when evidence is lacking.

```mermaid
graph TD
    subgraph Static Skeleton [Static RAG Skeleton: Fixed Steps]
        RawQ[User Query] --> FixedRet[Fixed Retriever k=8]
        FixedRet --> FixedPrompt[Fixed Prompt Template]
        FixedPrompt --> FixedLLM[Generate Output]
        style Static Skeleton fill:#fee,stroke:#f88,stroke-width:1px
    end

    subgraph Adaptive System [Adaptive RAG System: Dynamic & Self-Checking]
        UserQ[User Query] --> Router{Query Intent Router}
        Router -->|Broad Question| BroadPath["Expand k=40, MMR Diversity,<br>Cross-Encoder Rerank"]
        Router -->|Numeric Question| NumPath["k=20, Disable Compression,<br>Preserve Units"]

        BroadPath & NumPath --> Judge{"RAGAS Online Judge<br>Faithfulness Check"}
        Judge -->|Score >= 0.75| Deliver[Deliver Answer]
        Judge -->|Score < 0.75| Repair[Trigger Self-Corrective Repair Pass]
        Repair --> Deliver
        style Adaptive System fill:#efe,stroke:#8f8,stroke-width:1px
    end
```

---

## 2. The 5 Core System Decision Axes

When designing production systems, engineers balance trade-offs across 5 primary axes:

| Decision Axis | Architectural Trade-Off | System Strategy |
| :--- | :--- | :--- |
| **1. Latency vs. Accuracy vs. Cost** | Reranking, expansion, and multi-pass evaluation boost accuracy but increase latency and token spend. | Use lightweight routers to bypass heavy rerankers for simple queries. |
| **2. Open-Domain vs. Narrow-Domain** | Narrow domains (finance, legal) carry high hallucination risk. | Enforce strict refusal lines ("Say 'I don't know'") and corrective verification loops. |
| **3. Ground-Truth Availability** | Benchmarking gold datasets allows offline regression testing. | Use online RAGAS metrics (Faithfulness, Relevancy) for real-time traffic monitoring. |
| **4. Failure Tolerance** | Can the system safely admit ignorance? | Support chatbots can refuse; marketing tools can provide hedged suggestions. |
| **5. Freshness vs. Stability** | Rapidly updating corpora demand real-time streaming ingestion. | Partition corpora into "Hot" (recent) and "Cold" (archive) vector stores. |

---

## 3. The 5-Stage RAG Pipeline Knobs

Every RAG system controls 5 distinct execution stages:

```mermaid
flowchart LR
    A["1. Ingest<br>(Loaders, Metadata)"] --> B["2. Retrieve<br>(Hybrid, Filters, k)"]
    B --> C["3. Prepare<br>(Rerank, Dedup, Budget)"]
    C --> D["4. Prompt<br>(System Rules, Memory)"]
    D --> E["5. Generate<br>(LLM, Temp, Verification)"]
```

1. **Ingest Stage**: HTML stripping, section hierarchy extraction, and metadata tagging (`heading`, `ts`, `tenant_id`).
2. **Retrieve Stage**: Tuning candidate depth $k$ ($16–40$), hybrid search weight $\alpha$ ($0.3$ dense vs $0.7$ sparse), and namespace isolation.
3. **Prepare Stage**: Cross-encoder reranking ($40 \rightarrow 8$), MMR diversity filtering, duplicate removal, and token context budgeting.
4. **Prompt Stage**: System instructions enforcing strict grounding, explicit citation format `[S1]`, and conversation history windowing.
5. **Generate Stage**: Setting low LLM temperature ($\le 0.2$), streaming token output, and running verification/repair chains.
