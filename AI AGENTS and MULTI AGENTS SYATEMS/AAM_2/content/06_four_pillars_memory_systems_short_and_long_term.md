# Submodule 06: Four Pillars — Memory Systems (Short & Long-Term)

## Objective
By the end of this submodule, you will be able to:
1. Explain **Pillar 2 (Memory)** as the provider of operational continuity for AI agents.
2. Differentiate between **Short-Term Working Memory** (Context Window) and **Long-Term Persistent Memory** (Vector DB / RAG).
3. Classify memory types into **Episodic**, **Semantic**, and **Procedural** memory.
4. Diagram the complete Retrieval-Augmented Generation (RAG) memory loop.

---

## 1. The Role of Memory in AI Agents

An agent without memory is stateless — it behaves like a chatbot that forgets who you are every 30 seconds. Memory provides the context and historical continuity required to accomplish complex, multi-step tasks across extended sessions.

```mermaid
graph TD
    subgraph AgentMemorySystem ["Agent Memory Architecture"]
        direction TB
        
        subgraph ShortTerm ["Short-Term / Working Memory (RAM)"]
            CW["LLM Context Window<br/>• Active Prompt & Messages<br/>• Intermediate Tool Scratchpad<br/>• Recent 10 Conversation Turns"]
        end
        
        subgraph LongTerm ["Long-Term Persistent Memory (Hard Drive)"]
            Epi["Episodic Memory<br/>(Log of past session experiences & user interactions)"]
            Sem["Semantic Memory<br/>(Factual Knowledge Base & Embeddings via RAG)"]
            Proc["Procedural Memory<br/>(System Prompts, Tool Rules, Workflows)"]
        end
        
        ShortTerm <-->|Context Flushing & Retrieval| LongTerm
    end
```

---

## 2. Short-Term Memory (Working Memory)

Short-Term Memory acts as the agent's immediate scratchpad. It is powered directly by the LLM's **Context Window**.

### Characteristics & Limitations
* **Function**: Holds active dialogue, recent tool outputs, intermediate reasoning traces, and current task state.
* **Speed**: Instantaneous access (in-memory within the attention mechanism).
* **Limitations**:
  1. **Token Capacity Constraints**: Context windows (e.g., 128k or 1M tokens) are finite.
  2. **Cost & Latency Scaling**: Processing massive context windows increases cost and inference latency quadratically.
  3. **"Lost in the Middle" Effect**: LLMs pay higher attention to tokens at the beginning and end of long prompts, sometimes neglecting middle context.

### Context Management Strategies
* **Sliding Window Memory**: Retains only the $N$ most recent message turns, dropping old turns.
* **Summarization Memory**: Periodically compresses old conversation turns into a running text summary using a background LLM call.

---

## 3. Long-Term Memory (Persistent Vector Memory & RAG)

To remember user preferences, company documents, or past experiences across sessions, agents rely on **Long-Term Memory** powered by Vector Databases (e.g., ChromaDB, Pinecone, Qdrant).

```mermaid
sequenceDiagram
    autonumber
    participant User as User Prompt
    participant Agent as Agent Orchestrator
    participant Embedder as Text Embedding Model
    participant VDB as Vector Database
    participant LLM as LLM Core

    User->>Agent: "What is my dietary restriction for dinner?"
    Agent->>Embedder: Convert query to vector embedding
    Embedder-->>Agent: Vector: [0.012, -0.453, 0.891, ...]
    Agent->>VDB: Similarity Search (Cosine Distance)
    VDB-->>Agent: Retrieved Memory Chunk: "User preference: Vegetarian (stored 3 weeks ago)"
    
    Agent->>LLM: Augmented Prompt: Context + Query
    LLM-->>User: "You are a vegetarian, so I will filter for vegetarian Italian restaurants."
```

### The 3 Types of Cognitive Long-Term Memory

| Memory Type | Human Analogy | Agent Implementation | Example |
| :--- | :--- | :--- | :--- |
| **Episodic Memory** | Remembering your 10th birthday party. | Event logs stored with timestamps in relational or vector DBs. | `"User requested flight booking to Paris on Sept 14th."` |
| **Semantic Memory** | Knowing that Paris is the capital of France. | Document chunk embeddings indexed in Vector DBs via RAG. | `"Company Refund Policy: Cancellations within 24h get 100% refund."` |
| **Procedural Memory** | Knowing how to ride a bicycle. | Hardcoded system instructions, tool schemas, and workflow DAGs. | `"To call get_weather(), supply city as string."` |

---

## 4. Vector Embeddings & Similarity Search Math

Information is converted into dense high-dimensional vectors. When a query arises, the agent measures closeness using **Cosine Similarity**:

$$\text{Cosine Similarity}(A, B) = \frac{A \cdot B}{\|A\| \|B\|} = \frac{\sum_{i=1}^{n} A_i B_i}{\sqrt{\sum_{i=1}^{n} A_i^2} \sqrt{\sum_{i=1}^{n} B_i^2}}$$

* Score of $1.0$: Identical semantic meaning.
* Score of $0.0$: Orthogonal / completely unrelated meaning.

---

## 5. Key Takeaways

1. **Short-Term = Working Memory**: Managed by the LLM context window; fast but constrained by token limits and latency.
2. **Long-Term = Persistent Memory**: Managed by Vector DBs and RAG pipelines; provides infinite scale across sessions.
3. **Tripartite Taxonomy**: Structuring memory into Episodic (events), Semantic (facts), and Procedural (rules) ensures clean memory architecture.

---

## Next Steps
Proceed to **[Submodule 07: Four Pillars — Planning, Reasoning, and ReAct](07_four_pillars_planning_reasoning_and_react.md)** to explore how agents break goals into sub-tasks using reasoning loops.
