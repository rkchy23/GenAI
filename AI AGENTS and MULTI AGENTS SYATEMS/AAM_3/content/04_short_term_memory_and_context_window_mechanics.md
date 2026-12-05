# Submodule 04: Short-Term Memory & Context Window Mechanics

## Objective
By the end of this submodule, you will be able to:
1. Explain the mechanics of **Short-Term (Working) Memory** as managed by the LLM context window.
2. Analyze **Overflow Forgetting** as a structural hard cutoff mechanism.
3. Evaluate the technical and financial trade-offs between **Small** and **Large Context Windows**.
4. Implement eviction, summarization, and **Relevance Scoring Algorithms** to manage working memory.

---

## 1. Short-Term Memory: The Working Scratchpad

**Short-Term Memory** represents the agent's active workspace. In transformer-based LLMs, short-term memory is bounded entirely by the **Context Window** — the maximum sequence of tokens the model can attend to during a single inference forward pass.

```mermaid
graph LR
    subgraph ContextWindow ["Short-Term Working Memory Scratchpad"]
        SysPrompt["System Prompt & Tools"]
        UserTurns["Active Dialogue Turns"]
        ToolOutputs["Intermediate ReAct Tool Outputs"]
    end

    ContextWindow -->|Passed Every Turn| LLMCore["LLM Attention Mechanism"]
    LLMCore -->|Generates| Response["Next Assistant Response"]
```

### Key Characteristics
* **Volatile**: Cleared automatically when a session ends or when token limits push context out.
* **Low Latency**: Directly accessible inside the self-attention matrix without external database queries.
* **Strictly Capacity-Constrained**: Bounded by token limits (e.g., 4K, 32K, 128K tokens).

---

## 2. Overflow Forgetting (Structural Hard Cutoffs)

Unlike human memory, which experiences gradual decay, LLM short-term memory suffers from **Overflow Forgetting** — a binary structural hard cutoff.

```mermaid
sequenceDiagram
    autonumber
    participant User as User
    participant Buffer as Context Window Buffer (Cap: 4,000 Tokens)
    participant LLM as LLM Core

    User->>Buffer: Turn 1: "I am severely allergic to penicillin." (100 tokens)
    Buffer->>LLM: Context = [Turn 1] -> LLM acknowledges allergy

    Note over User,LLM: Conversation continues for 25 turns (Buffer fills to 4,000 tokens)

    User->>Buffer: Turn 26: "What antibiotic should I take for my throat?"
    Note over Buffer: Context Window Overflows! Turn 1 is evicted (pushed out).
    Buffer->>LLM: Context = [Turns 5 to 26] (Turn 1 is completely invisible!)
    LLM-->>User: ⚠️ "You can take Penicillin V." (DANGEROUS ALLERGY FORGETTING!)
```

### Critical Risks of Overflow Forgetting
1. **Invisible Eviction**: The model emits zero warning to the user when early context is dropped.
2. **Broken Coherence**: The agent acts "forgetful" or contradicts earlier agreed-upon rules.
3. **Safety Violations**: Dropping system guardrails, user allergies, or security roles buried in early turns.

---

## 3. Trade-offs: Small vs. Large Context Windows

```mermaid
graph TD
    subgraph SmallWindow ["Small Context Window (e.g., 4K - 8K Tokens)"]
        S_Cost["✅ Low Inference Cost ($ / 1M tokens)"]
        S_Speed["✅ Fast Response Latency (TTFT)"]
        S_Forget["❌ Frequent Overflow & Forgetting"]
    end

    subgraph LargeWindow ["Large Context Window (e.g., 128K - 1M Tokens)"]
        L_Coherence["✅ Long Conversation Coherence"]
        L_Cost["❌ Quadratic Compute & High Financial Cost"]
        L_Noise["❌ 'Lost in the Middle' & Noise Dilution"]
    end
```

### Comparative Analysis Table

| Dimension | Small Context Window | Large Context Window |
| :--- | :--- | :--- |
| **Inference Latency** | Low (milliseconds). | High (seconds). |
| **Token Cost** | Highly economical. | Quadratic cost scaling over extended chats. |
| **Context Retention** | Drops old dialogue quickly. | Retains long chat histories. |
| **Attention Focus** | Sharp focus on immediate tokens. | Vulnerable to "Lost in the Middle" attention degradation. |
| **Noise Vulnerability** | Low noise dilution. | High — irrelevant small talk dilutes critical instructions. |

---

## 4. Forgetting & Prioritization Strategies

To prevent critical facts from being evicted while avoiding bloat, frameworks employ 3 memory management strategies:

```mermaid
flowchart TD
    subgraph MemoryManagement ["Working Memory Optimization"]
        Raw["Incoming Context Overflow"]
        
        Raw --> Strategy1["1. Naïve FIFO Eviction<br/>(Drop oldest tokens sequentially)"]
        Raw --> Strategy2["2. Summarization Compression<br/>(Compress old turns into a running text summary)"]
        Raw --> Strategy3["3. Relevance & Importance Scoring<br/>(Retain high-importance flagged tokens)"]
    end
```

### Importance Scoring Formula
Advanced memory managers score context items to determine eviction priority:

$$\text{Memory Score} = w_1 \cdot \text{Similarity}(q, m) + w_2 \cdot \text{RecencyScore}(m) + w_3 \cdot \text{ImportanceFlag}(m)$$

Where:
* $\text{Similarity}(q, m)$: Cosine similarity between current user query $q$ and memory token $m$.
* $\text{RecencyScore}(m)$: Time decay factor $e^{-\lambda \Delta t}$.
* $\text{ImportanceFlag}(m)$: High score assigned to developer-flagged constraints (e.g., allergies, user IDs).

---

## 5. Key Takeaways

1. **Short-Term Memory is the Context Window**: Volatile, low-latency, but strictly bounded by token limits.
2. **Overflow is Binary and Sudden**: When context overflows, old tokens drop completely out of sight without warnings.
3. **Forgetting is a Feature**: Intelligent agents use importance scoring and summarization to evict small talk while preserving safety constraints.

---

## Next Steps
Proceed to **[Submodule 05: Long-Term Memory Lifecycle Operations](05_long_term_memory_lifecycle_operations.md)** to inspect the 6 lifecycle operations of persistent memory.
