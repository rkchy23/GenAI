# Module 8: Scaling RAG: Sharding, Partitioning & Multi-Tier Routing

In this module, we explore techniques for scaling enterprise RAG applications using **Tenant**, **Topic**, and **Time-based Sharding**, and design multi-tier fallback routers to maintain low latency.

---

## 1. Why Shard & Partition Corpora?

As document repositories grow to millions of chunks across multiple departments, two critical bottlenecks emerge:

1. **Latency Inflation**: Searching a massive global index degrades $p95$ vector retrieval latency.
2. **Relevance Degradation**: Broad unstructured indices drag in off-domain noise, corrupting LLM context windows.

Sharding divides corpora into logical partitions. At query time, the system searches **only the small relevant slice** required for that query.

```mermaid
graph TD
    UserQ[User Query] --> Router{"Intent & Tenant Router"}
    Router -->|Tenant A + Recipes| ShardA["Tenant A Namespace<br>(Recipes Partition)"]
    Router -->|Tenant B + Equipment| ShardB["Tenant B Namespace<br>(Equipment Partition)"]
    Router -->|Public FAQs| ShardGlobal["Global Shared Namespace<br>(Public FAQs Partition)"]

    ShardA & ShardB & ShardGlobal --> CandidatePool[Filtered Candidates]
    CandidatePool --> Rerank[Cross-Encoder Reranker]
```

---

## 2. The 3 Practical Sharding Strategies

### 1. Tenant-Wise Sharding (Multi-Tenant Isolation)
* **Concept**: Each client, franchise, or department receives its own isolated namespace (`namespace="tenant_123"`).
* **Benefits**: Guarantees zero cross-tenant data leakage and restricts retrieval scope.

### 2. Topic-Wise Sharding (Subject Classification)
* **Concept**: Partitions content by subject matter (e.g., `recipes`, `equipment`, `policy`, `hr`).
* **Benefits**: Querying a consumer taste question ignores technical equipment manuals, reducing context noise.

### 3. Time-Wise Sharding (Freshness Tiers)
* **Concept**: Splits documents into **Hot** (last 90 days), **Warm** (last 1 year), and **Cold** (historical archives).
* **Benefits**: Searches recent updates first, falling back to older archives only when needed.

---

## 3. Comparison: Pinecone Namespaces vs. Separate Vector Indices

| Feature | Pinecone Namespaces (Logical) | Separate Vector Indices (Physical) |
| :--- | :--- | :--- |
| **Isolation Level** | Logical separation within one index. | Hard physical infrastructure separation. |
| **Cost & Overhead** | Low cost; single index resource management. | Higher cost; requires managing multiple indices. |
| **Use Case** | Ideal for many small-to-medium tenants. | Ideal for large enterprise tenants requiring strict isolation. |
| **Freshness Maintenance**| Easy metadata filtering updates. | Supports blue-green index deployment cutovers. |

---

## 4. Python Implementation: Sharded Router with Fallback Ladder

The following Python script routes queries to tenant and topic partitions, executing a deterministic fallback ladder if initial search yields zero hits:

```python
def multi_tier_sharded_retriever(query: str, user_tenant: str, vector_store):
    # 1. Classify Intent
    ql = query.lower()
    if any(w in ql for w in ["temp", "ratio", "bar", "grind", "sop"]):
        topic_filter = "equipment"
        alpha = 0.70  # Keyword-leaning for specs
    else:
        topic_filter = "recipes"
        alpha = 0.30  # Semantic-leaning for taste
        
    print(f"Routing to Tenant: '{user_tenant}', Topic: '{topic_filter}', Alpha: {alpha}")
    
    # 2. Tier 1: Search Tenant Hot Partition
    primary_filter = {"topic": topic_filter, "tier": "hot"}
    retriever_hot = vector_store.as_retriever(
        search_kwargs={
            "k": 8,
            "filter": primary_filter,
            "namespace": user_tenant
        }
    )
    hits = retriever_hot.get_relevant_documents(query)
    if hits:
        return hits
        
    # 3. Tier 2: Relax Freshness Filter (Search All Tiers in Tenant)
    print("Hot tier empty. Relaxing freshness filter to warm/cold...")
    relaxed_filter = {"topic": topic_filter}
    retriever_tenant_all = vector_store.as_retriever(
        search_kwargs={
            "k": 12,
            "filter": relaxed_filter,
            "namespace": user_tenant
        }
    )
    hits = retriever_tenant_all.get_relevant_documents(query)
    if hits:
        return hits
        
    # 4. Tier 3: Fallback to Global Shared Knowledge Base
    print("Tenant partition empty. Falling back to global public FAQs...")
    retriever_global = vector_store.as_retriever(
        search_kwargs={
            "k": 8,
            "namespace": "global_faqs"
        }
    )
    return retriever_global.get_relevant_documents(query)
```
