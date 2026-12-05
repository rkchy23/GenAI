# Submodule 03: Storage Tech — Vectors & Knowledge Graphs

## Objective
By the end of this submodule, you will be able to:
1. Explain the underlying storage architectures supporting modern AI agent memory.
2. Architecture **Vector Database Storage** using high-dimensional dense embeddings and Approximate Nearest Neighbor (ANN) search.
3. Construct **Knowledge Graph Storage** using Nodes (Entities) and Edges (Relationships) for multi-hop graph reasoning.
4. Compare Vector DBs and Knowledge Graphs across retrieval style, reasoning power, and scalability.

---

## 1. Overview: How Agents Under the Hood Remember

Just as the human brain divides memory across specialized neural regions, modern AI agents store memory in specialized database engines. Instead of relying purely on raw text transcripts, agents convert unstructured interactions into two primary storage representations:

```mermaid
graph TD
    subgraph StorageTech ["Memory Storage Paradigm Split"]
        Raw["Raw User Interactions & Facts"]
        
        Raw -->|Embedding Generator| VDB["1. Vector Database Storage<br/>• Dense numerical floating-point vectors<br/>• Semantic similarity search (Cosine distance)"]
        Raw -->|Graph Triplet Extractor| KG["2. Knowledge Graph Storage<br/>• Nodes (Entities) & Edges (Relationships)<br/>• Multi-hop path reasoning & inference"]
    end
```

---

## 2. Vector Database Storage (Semantic Similarity)

A **Vector Database** stores text interactions, user preferences, and document chunks as high-dimensional floating-point vectors (embeddings).

```mermaid
sequenceDiagram
    autonumber
    participant User as User
    participant Agent as Agent Core
    participant Embedder as Embedding Model
    participant VectorDB as Vector Database (e.g. Chroma/Pinecone)

    User->>Agent: "I prefer vegetarian meals."
    Agent->>Embedder: Convert statement to vector
    Embedder-->>Agent: Vector: [0.012, -0.453, 0.891, ...]
    Agent->>VectorDB: Upsert Vector + Metadata {user_id: 101, tag: "diet"}

    Note over User,VectorDB: 2 Weeks Later in a New Chat Session
    User->>Agent: "Book me a flight to New York."
    Agent->>Embedder: Embed query "New York flight preferences"
    Embedder-->>Agent: Query Vector: [0.015, -0.440, 0.880, ...]
    Agent->>VectorDB: ANN Similarity Search (Top-k=1)
    VectorDB-->>Agent: Retrieved Memory: "User prefers vegetarian meals"
    Agent-->>User: "Flight to NY booked with a vegetarian meal selected!"
```

### Key Advantages of Vector DB Storage
* **Semantic Similarity**: Matches concepts with similar underlying meaning even when different words are used (*"vegetarian"* matches *"plant-based diet"*).
* **Extreme Scalability**: Sub-linear retrieval latency over millions of embeddings using Approximate Nearest Neighbor (ANN) algorithms (HNSW, IVF).

---

## 3. Knowledge Graph Storage (Interconnected Relationships)

While Vector DBs excel at finding "similar" text snippets, they struggle with explicit multi-hop logical relationships. A **Knowledge Graph** stores memory as a web of connected entities:

* **Nodes (Entities)**: Represent discrete objects, people, locations, or concepts (e.g., `User`, `Hilton Hotels`, `London`).
* **Edges (Relationships)**: Represent directional, typed connections linking nodes together (e.g., `PREFERS`, `LOCATED_IN`).

```mermaid
graph LR
    subgraph KnowledgeGraph ["Knowledge Graph Network Structure"]
        UserNode(("User: Alex"))
        HotelNode(("Hotel: Hilton"))
        CityNode(("City: London"))
        AirportNode(("Airport: Heathrow"))

        UserNode -->|PREFERS| HotelNode
        HotelNode -->|LOCATED_IN| CityNode
        CityNode -->|SERVICED_BY| AirportNode
    end
```

### Multi-Hop Reasoning Example
Suppose a user asks: *"Book me a hotel in London."*

1. **System without Knowledge Graph**: Performs a generic search for top London hotels, ignoring personal preferences.
2. **System with Knowledge Graph**: Traverses the relational paths:
   $$\text{User} \xrightarrow{\text{PREFERS}} \text{Hilton} \xrightarrow{\text{LOCATED\_IN}} \text{London}$$
   The agent infers: *"Alex prefers Hilton, and Hilton has a property in London $\rightarrow$ Recommend Hilton London!"*

---

## 4. Comparison Matrix: Vector DB vs. Knowledge Graph

| Dimension | Vector Database Storage | Knowledge Graph Storage |
| :--- | :--- | :--- |
| **Data Representation** | High-dimensional dense vectors (e.g., 1536-dim arrays). | Graph Triplets (`Subject -> Predicate -> Object`). |
| **Search Mechanism** | Nearest Neighbor vector distance (Cosine, Euclidean). | Graph path traversal, Cypher/SPARQL queries, Graph neural nets. |
| **Primary Strength** | Unstructured semantic search & fuzzy matching. | Explicit relational reasoning & multi-hop link inference. |
| **Handling Ambiguity** | High — handles synonyms and natural language fuzziness gracefully. | Low — requires explicit entity and relationship resolution. |
| **Scalability** | Extremely high for millions of text chunks. | High, but multi-hop graph traversals can become compute-intensive. |
| **Best Used For** | Retrieval-Augmented Generation (RAG), unstructured chat logs. | Structured user profiles, organizational hierarchies, complex domain ontologies. |

---

## 5. Hybrid Storage (GraphRAG)

Leading enterprise agent architectures combine both approaches into a **Hybrid GraphRAG** paradigm:

```mermaid
flowchart TD
    UserQuery["User Prompt"] --> HybridEngine["Hybrid Search Engine"]
    
    HybridEngine -->|1. Fuzzy Semantic Match| VDB["Vector DB Search<br/>(Retrieves unstructured transcripts)"]
    HybridEngine -->|2. Exact Relational Link| KG["Knowledge Graph Traversal<br/>(Retrieves entity preferences)"]

    VDB --> Fusion["Context Fusion Layer"]
    KG --> Fusion
    
    Fusion --> LLM["LLM Final Synthesis"]
```

---

## 6. Key Takeaways

1. **Vector DBs for Semantic Similarity**: Convert unstructured text into dense vectors for fast, fuzzy similarity search.
2. **Knowledge Graphs for Relational Inference**: Connect entities via typed edges, enabling multi-hop reasoning (`User -> prefers -> Brand -> located_in -> City`).
3. **GraphRAG is the Gold Standard**: Combining Vector DBs with Knowledge Graphs provides both fuzzy natural language recall and strict relational logic.

---

## Next Steps
Proceed to **[Submodule 04: Short-Term Memory and Context Window Mechanics](04_short_term_memory_and_context_window_mechanics.md)** to analyze context window limits, overflow forgetting, and eviction algorithms.
