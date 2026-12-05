# Module 1: Introduction to RAG Evaluations & RAGAS

In this module, we examine why traditional Information Retrieval (IR) metrics (Recall@K, Precision@K) are insufficient for evaluating Retrieval-Augmented Generation (RAG) systems, introduce the **RAGAS** evaluation framework, and establish RAGAS as the real-time system dashboard for AI applications.

---

## 1. Why Traditional IR Metrics Are Not Enough

Standard Information Retrieval (IR) setups measure retriever quality using **Recall@K** (fraction of relevant documents retrieved) and **Precision@K** (fraction of retrieved documents that are relevant). 

While these metrics audit the retrieval pipe, they **stop at the retriever phase** and fail to measure end-to-end system quality.

```mermaid
graph TD
    subgraph Traditional IR Evaluation [Traditional IR Metrics: Evaluates Pipe Only]
        Q1[User Query] --> Ret1[Retriever Engine]
        Ret1 --> Docs1[Retrieved Top-K Chunks]
        Docs1 --> IRMetrics["IR Evaluation<br>(Recall@K & Precision@K)"]
        style IRMetrics fill:#fee,stroke:#f88,stroke-width:1px
    end

    subgraph RAGAS Evaluation [RAGAS Framework: End-to-End Evaluation]
        Q2[User Query] --> Pipeline[Full RAG Pipeline]
        Pipeline --> Context[Retrieved Context]
        Pipeline --> Answer[Generated LLM Answer]
        Context & Answer & Q2 --> RAGASDashboard["RAGAS Assessment Engine<br>(Faithfulness, Relevancy, Recall, Utilization)"]
        style RAGASDashboard fill:#efe,stroke:#8f8,stroke-width:1px
    end
```

### The Blind Spot of IR Metrics
Consider a scenario where the retriever pulls three relevant passages detailing Ashwagandha coffee's adaptogenic properties and earthy taste. 
* **Recall@K & Precision@K score 1.0 (Perfect)** because the documents were correctly fetched.
* However, the LLM generates: *"Ashwagandha coffee is a sweet, berry-flavored beverage from South America."*

Traditional IR metrics will report success, yet the end-user receives a completely hallucinated response. A RAG system is not just a retriever—it is a conversation engine judged by **trust, usefulness, and grounded clarity**.

---

## 2. What is RAGAS?

**RAGAS** (Retrieval-Augmented Generation Assessment) is an evaluation framework designed to score the end-to-end user experience by evaluating the triad of **User Query**, **Retrieved Context**, and **Generated Answer** together.

```mermaid
graph LR
    UserQuery["1. User Query"] <-->|Answer Relevancy| GeneratedAnswer["2. Generated Answer"]
    GeneratedAnswer <-->|Faithfulness| RetrievedContext["3. Retrieved Context"]
    RetrievedContext <-->|Context Recall & Precision| UserQuery
```

---

## 3. The 4 Core RAGAS Pillars

RAGAS evaluates RAG pipelines across four primary dimensions:

| Pillar Metric | Assessment Question | Target Failure Mode |
| :--- | :--- | :--- |
| **Faithfulness** | Is every claim in the answer strictly supported by the retrieved context? | Eliminates hallucinations and invented facts. |
| **Answer Relevancy** | Does the generated answer directly address the user's question? | Prevents fluent but off-topic responses. |
| **Context Relevancy** | Are the retrieved document chunks concise and directly on-topic? | Detects noise and irrelevancy in retrieval. |
| **Context Utilization** | Did the LLM actually leverage the retrieved context, or ignore it? | Prevents wasted context windows and high token costs. |

---

## 4. The Toolbox vs. Dashboard Analogy

* **The Toolbox (Pipeline Knobs)**: Rerankers (`SentenceTransformerRerank`), Multi-Query expansion, MMR diversity splitters, context compressors, and metadata filters are your tools.
* **The Dashboard (RAGAS Metrics)**: RAGAS provides the real-time telemetry dashboard. It informs you when turning a knob improves quality, and when it introduces unexpected trade-offs (e.g., higher recall causing lower faithfulness due to added noise).
