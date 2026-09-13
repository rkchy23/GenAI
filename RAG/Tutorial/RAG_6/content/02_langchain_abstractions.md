# Module 2: LangChain Core Abstractions & RAG Architecture

In this module, we introduce LangChain—a framework for building LLM-powered applications—and explore its core architectural layers and how they compose to build RAG pipelines.

---

## 1. LangChain Architectural Layers for RAGs

LangChain organizes LLM orchestration into modular, swappable layers:

```mermaid
graph TD
    %% Layers
    subgraph Data Connection Layer [Data Connection Layer]
        Loaders[Document Loaders] --> Splitters[Text Splitters]
        Splitters --> Embeds[Embeddings Wrappers]
        Embeds --> VStores[Vector Stores]
        VStores --> Retrievers[Retrievers]
    end

    subgraph Model IO Layer [Model I/O Layer]
        Prompts[Prompt Templates] --> Models[LLM Wrappers Chat Models]
        Models --> Parsers[Output Parsers]
    end

    subgraph Orchestration Layers [Chains & Agents Layers]
        LCEL[Chains / LCEL Expression Language] --> Memory[Memory System]
        LCEL --> Agents[Decision Agents / Toolkits]
    end

    %% Data flow in RAG
    Retrievers -->|Context| Prompts
```

---

## 2. Why LangChain Exists

Building RAG applications manually leads to several recurring challenges:
- **State and Memory**: How to manage conversation history across multi-turn sessions.
- **Unified Interfaces**: How to switch from one LLM provider (e.g., OpenAI) to another (e.g., Gemini) without changing downstream logic.
- **Data Integration**: How to ingest from databases, PDFs, Notion, or Slack uniformly.
- **Pipelines**: How to coordinate multi-step retrieval, validation, and generation loops.

LangChain provides standardized components and composability rules to solve these problems cleanly.

---

## 3. Core Building Blocks

1. **LLM & Chat Model Wrappers**: Standardized interface to call models (OpenAI, Gemini, HuggingFace, Anthropic).
2. **Prompt Templates**: Structured wrappers that allow placeholders (e.g., `{context}`, `{query}`) to be populated dynamically.
3. **Chains**: Sequences of operations (e.g., Prompt $\rightarrow$ LLM $\rightarrow$ Parser) that define the logical flow of the application.
4. **Retrievers**: High-level abstractions that fetch relevant documents. Retrievers can be vector stores, hybrid ensembles, or self-querying.
5. **Vector Stores**: Integrations with databases like Pinecone, FAISS, Milvus, and Chroma.
6. **Memory**: Built-in objects to store and summarize short-term dialogue and long-term facts (e.g., `ConversationBufferMemory`, `ConversationSummaryMemory`).
7. **Agents**: LLM-driven decision makers that choose which tools (retrievers, calculators, APIs) to invoke to complete a task.
8. **Evaluation & Tracing**: Integrations with LangSmith for logging, performance audits, cost tracking, and unit testing.

---

## 4. How Modules Map to RAG Tasks

When building a RAG system, the LangChain modules map directly to our universal skeleton steps:
- **Ingestion**: Handled by `DocumentLoaders` and `TextSplitters`.
- **Query Mapping**: Handled by `Embeddings` and specialized query-transformation retrievers.
- **Candidate Matching**: Handled by `VectorStores` and `BaseRetriever` configurations.
- **Context Preparation**: Handled by `DocumentCompressors` and custom processing steps.
- **Response Orchestration**: Handled by `ChatPromptTemplates` and `Chains` using LangChain Expression Language (LCEL).
