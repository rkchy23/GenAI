# Submodule 05: Long-Term Memory Lifecycle Operations

## Objective
By the end of this submodule, you will be able to:
1. Explain the **6 Operational Stages** of the Long-Term Memory Lifecycle.
2. Architecture memory pipelines for **Generating**, **Storing**, **Retrieving**, **Integrating**, **Updating**, and **Deleting** agent memories.
3. Formulate hybrid retrieval scoring formulas combining similarity, recency, and importance.
4. Implement versioning and cascading delete strategies to maintain data integrity.

---

## 1. The 6-Stage Memory Lifecycle

Long-term memory in production AI agents functions as a managed filing system. Data must be processed through six explicit lifecycle stages:

```mermaid
flowchart TD
    Stage1["1. GENERATION<br/>(Extract & Embed Facts)"] --> Stage2["2. STORAGE<br/>(Hot Vector + Cold Log DB)"]
    Stage2 --> Stage3["3. RETRIEVAL<br/>(ANN Search & Hybrid Scoring)"]
    Stage3 --> Stage4["4. INTEGRATION<br/>(Context Append to LLM Prompt)"]
    Stage4 --> Stage5["5. UPDATING<br/>(Append Versioning & Consolidation)"]
    Stage5 --> Stage6["6. DELETING / FORGETTING<br/>(Soft/Hard Delete & Cascade)"]
```

---

## 2. Detailed Breakdown of the 6 Stages

### Stage 1: Memory Generation (What to Capture)
* **Process**: When a user speaks, the system decides whether the input contains long-term value (e.g., dietary restrictions, preferences, accounts) versus transient small talk.
* **Extraction Techniques**:
  * *Rule-Based Keywords*: Regex matching high-value trigger words (`allergic`, `ssn`, `prefer`).
  * *LLM-Based Extraction*: Passing text to an extraction schema to format structured JSON.
* **Outputs**: Raw note + Structured JSON fact + Vector embedding.

### Stage 2: Memory Storage (Where to Keep It)
* **Dual Storage Architecture**:
  * **Hot Vector Storage**: Stores vector embeddings and metadata for fast Approximate Nearest Neighbor (ANN) retrieval.
  * **Cold Log Storage**: Stores raw encrypted chat transcripts for auditing and legal provenance.
* **Security & Isolation**: Uses per-tenant/per-user namespaces to prevent cross-tenant data leaks and encrypts memories at rest.

### Stage 3: Memory Retrieval (Finding Relevant Facts)
Retrieval follows a 3-step pipeline:
1. **Metadata Pre-Filtering**: Restricts candidates by `user_id`, `tenant_id`, and `consent_status`.
2. **ANN Vector Search**: Computes Cosine Similarity over vector embeddings to fetch top-$k$ candidates.
3. **Hybrid Scoring & Re-ranking**: Evaluates candidates against a weighted score:

$$\text{Final Score} = 0.6 \cdot \text{CosineSimilarity} + 0.3 \cdot \text{RecencyBoost} + 0.1 \cdot \text{ImportanceRating}$$

```mermaid
sequenceDiagram
    autonumber
    participant User as User Prompt
    participant System as Retrieval Engine
    participant VDB as Vector Index

    User->>System: "Can I eat peanut butter?"
    System->>VDB: Pre-filter: user_id = 101
    System->>VDB: ANN Search (query="peanut butter allergy")
    VDB-->>System: Candidate Memory: "Allergic to peanuts and sesame" (Score = 0.92)
    System-->>System: Pass retrieved memory snippet to LLM prompt
```

### Stage 4: Memory Integration (Grounding Answers)
Injects retrieved memories into the LLM context prompt:
```text
[RETRIEVED MEMORY (Aug 2, 2025)]: "User is allergic to peanuts and sesame."
[CURRENT QUERY]: "Can I eat peanut butter?"

INSTRUCTION: Answer the query strictly respecting the retrieved memory.
```

### Stage 5: Memory Updating (Keeping Facts Fresh)
When user facts change, the agent must update its memory without destroying audit trails:
* **Append + Versioning (Recommended)**: Mark version 1 (`v1: prefers coffee`) as superseded and append version 2 (`v2: prefers tea`).
* **Derived Summary Consolidation**: Recompute higher-level summaries whenever underlying base facts mutate.

### Stage 6: Deleting & Forgetting (Safe Removal)
* **Soft Delete**: Flag record as `is_deleted = True` to exclude it from retrieval while retaining historical compliance logs.
* **Hard Delete**: Physically erase text, metadata, and vector embeddings from storage (mandatory under GDPR *"Right to be Forgotten"*).
* **Cascading Delete**: Invalidate or recompute any derived summary built upon a deleted memory chunk.

---

## 3. Comprehensive Master Lifecycle Table

| Stage | Simple Objective | Mechanism / How it Works | Production Best Practice | Common Pitfall |
| :--- | :--- | :--- | :--- | :--- |
| **1. Generation** | Decide what to write down. | Extract facts via rules/LLM $\rightarrow$ generate embeddings. | Tag with source provenance & timestamp. | Over-capturing noise or under-capturing facts. |
| **2. Storage** | File notes in right folders. | Vector DB (hot) + SQL/Log DB (cold). | Namespace by `user_id` & encrypt PII at rest. | Storing raw PII without encryption or mixing tenants. |
| **3. Retrieval** | Search notes to answer query. | Metadata filter $\rightarrow$ ANN search $\rightarrow$ Re-ranking. | Use hybrid scoring ($0.6\text{sim} + 0.3\text{rec} + 0.1\text{imp}$). | Returning stale, outdated, or hallucinated facts. |
| **4. Integration** | Ground prompt with facts. | Append memory snippets into context window. | Display memory provenance to user. | Exceeding token budget or blind trust of low-confidence items. |
| **5. Updating** | Keep notes fresh over time. | Versioning (`v1` $\rightarrow$ `v2`) & summary consolidation. | Append-only raw logs + scheduled consolidation. | Overwriting raw audit logs or leaving stale summaries. |
| **6. Deleting** | Remove notes safely. | Soft delete (flags) or Hard delete (purge vectors). | Enforce cascading deletes on derived summaries. | Forgetting to delete vector DB entries (data leakage). |

---

## 4. Key Takeaways

1. **6-Stage Lifecycle**: Memory flows systematically through Generation, Storage, Retrieval, Integration, Updating, and Deleting.
2. **Hybrid Retrieval**: Optimal retrieval combines vector similarity with recency decay and importance weighting.
3. **Append-Only Versioning**: Updating memories via versioning (`v1` $\rightarrow$ `v2`) maintains audit trails while keeping active recall accurate.

---

## Next Steps
Proceed to **[Submodule 06: Large-Scale Forgetting Strategies](06_large_scale_forgetting_strategies.md)** to inspect time-based, utility-based, and combined forgetting algorithms.
