# Module 1: Common Structure & Why Frameworks Matter

In this module, we review the universal skeleton of all Retrieval-Augmented Generation (RAG) pipelines, analyze the specific components we had to write manually in our previous labs, and outline why modular frameworks like LangChain are crucial for building production-scale RAG systems.

---

## 1. Manual RAG vs. LangChain Abstractions

The diagram below compares our manual construction of a RAG pipeline (where we wrote custom glue code for every transition) to LangChain's modular component architecture:

```mermaid
graph TD
    subgraph Manual Inefficient Approach [Manual RAG Pipeline]
        RawDoc[HTML File] -->|BeautifulSoup parsing| ClearText[Page Text]
        ClearText -->|Manual Loop| EmbedList[List of Vectors]
        EmbedList -->|pc.Index.upsert| PineconeRaw[(Pinecone DB)]
        
        UserQ[User Query] -->|model.encode| QVec[Query Vector]
        QVec -->|index.query| PineconeRaw
        PineconeRaw -->|Extract Metadata loop| ContextList[Context List]
        ContextList -->|manual String.format| RawPrompt[Raw String Prompt]
        RawPrompt -->|gemini.generate_content| FinalAns[Final Answer]
    end

    subgraph LangChain Unified Architecture [LangChain RAG Pipeline]
        LCDoc[DirectoryLoader] -->|Document Splitter| LCChunks[RecursiveSplitter]
        LCChunks -->|PineconeVectorStore.from_documents| LCPinecone[(Pinecone VectorStore)]
        
        LCPQ[User Query] -->|Retriever / MultiQuery| LCPinecone
        LCPinecone -->|Retrieved Documents| LCChain["Chaining Operator (|)<br>(Prompt | LLM | Parser)"]
        LCChain -->|Str/Json Parser| LCFinalAns[Consistent Answer]
    end

    style Manual Inefficient Approach fill:#fee,stroke:#f88,stroke-width:1px
    style LangChain Unified Architecture fill:#efe,stroke:#8f8,stroke-width:1px
```

---

## 2. The Universal Skeleton of a RAG

No matter whether we look at Memory RAGs, Branched RAGs, Adaptive RAGs, or Corrective RAGs, the skeleton beneath them all is identical. Each variation simply layers additional routing, validation, or state logic on top of this basic skeleton:

1. **Ingest and Store**: Load documents, parse and extract clean text, split into chunks, generate vector embeddings, and store them in a vector database alongside metadata (titles, keywords, timestamps).
2. **Query Transformation**: Shape the user's natural language input—paraphrase it, generate hypothetical answers (HyDE), or extract keyword filters—so it is represented in the exact language of the vector index.
3. **Retrieval of Candidates**: Query the index. Run dense vector matching for semantic context, sparse BM25 index lookups for keyword precision, or a hybrid combination.
4. **Context Preparation**: Score, normalize, deduplicate, re-rank, and select the best candidate passages, trimming them to fit context length token limits.
5. **Prompt Construction**: Inject the refined context and conversational history into a prompt template that isolates context from instructions.
6. **Generation and Answering**: Call the LLM to generate a natural language answer grounded strictly in the context.
7. **Optional Correction**: Validate the answer against the retrieved context to guarantee groundedness and trigger retry corrections if needed.

---

## 3. What We Implemented Manually

In our basic RAG labs, we built every single piece of this skeleton by hand:
- **Parsing Documents**: We used BeautifulSoup to parse HTML, stripping tags and locating headings.
- **Metadata Handling**: We manually populated dictionary key-values (`heading_keywords`, `ts`) to support Pinecone filters.
- **Embedding Generation**: We selected a SentenceTransformer model (MiniLM) and manually handled list conversions.
- **Sparse Indexing**: We set up a local BM25 instance to run keyword match retrieval alongside dense retrieval.
- **Retrieval Fusion**: We manually normalized dense and sparse similarity scores and fused them using weighted sums.
- **Prompt Building**: We managed formatting templates and file loaders manually.
- **Memory Management**: We manually maintained the rolling transcript list and debated context size growth.

---

## 4. Why This Matters

Writing a RAG system manually exposed us to the inner plumbing: we saw why metadata and score fusion improve recall, and how easily LLMs hallucinate without strict prompt scaffolding. However, maintaining this code in production is difficult. It results in a massive amount of glue code, brittle parsers, and custom index syncing logic.

By moving to LangChain, we replace this manual boilerplate with standardized, production-tested components, making our pipelines modular, monitorable, and scalable.
