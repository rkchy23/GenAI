# Master Guide: Building Advanced RAG Pipelines with LangChain

Welcome to the comprehensive master guide on building production-grade Retrieval-Augmented Generation (RAG) pipelines using LangChain. This guide contains full implementations, Mermaid flowcharts, and explanations of RAG components.

---

## Table of Contents
- [Module 1: Common Structure & Why Frameworks Matter](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/01_common_structure_and_introduction.md)
- [Module 2: LangChain Core Abstractions & RAG Architecture](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/02_langchain_abstractions.md)
- [Module 3: Knowledge Ingestion with LangChain](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/03_knowledge_ingestion.md)
- [Module 4: Query Transformations in LangChain](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/04_query_transformations.md)
- [Module 5: Hybrid Search & Re-Ranking in LangChain](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/05_retrieval_and_reranking.md)
- [Module 6: Context Preparation & Token Budgeting](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/06_context_preparation.md)
- [Module 7: Prompt Engineering & Response Verification](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/07_prompt_and_generation.md)
- [Module 8: LangChain Memory RAG Pipeline](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/08_memory_rag_langchain.md)
- [Module 9: Self-Adaptive RAG in LangChain](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/09_self_adaptive_rag_langchain.md)
- [Module 10: Conclusion](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_6/content/10_conclusion.md)

---

## Module 1: Common Structure & Why Frameworks Matter

### 1. Manual RAG vs. LangChain Component Architecture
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

### 2. Universal Skeleton
No matter whether we look at Memory RAGs, Branched RAGs, Adaptive RAGs, or Corrective RAGs, the core skeleton is identical: Ingest & Store $\rightarrow$ Query Transformation $\rightarrow$ Candidate Retrieval $\rightarrow$ Context Prep $\rightarrow$ Prompt Construction $\rightarrow$ LLM Generation $\rightarrow$ Verification.

---

## Module 2: LangChain Core Abstractions & RAG Architecture

LangChain organizes LLM orchestration into modular, swappable layers:

```mermaid
graph TD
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

    Retrievers -->|Context| Prompts
```

---

## Module 3: Knowledge Ingestion with LangChain

```mermaid
flowchart LR
    Folder["coffee_pages/"] -->|DirectoryLoader| Loader["1. Loader Module<br>(UnstructuredHTMLLoader)"]
    Loader -->|Raw Documents| Splitter["2. Splitter Module<br>(RecursiveCharacterTextSplitter)"]
    Splitter -->|Chunked Documents| Embedding["3. Embedding Module<br>(HuggingFace MiniLM)"]
    Embedding -->|Dense Vectors| PineconeStore["4. Indexing Module<br>(PineconeVectorStore)"]
    PineconeStore -.--> PineconeDB[("Pinecone DB")]
```

### Python Ingestion Implementation
```python
from langchain_community.document_loaders import DirectoryLoader, UnstructuredHTMLLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore

# Load, Split, Embed, and Index
loader = DirectoryLoader("coffee_pages", glob="**/*.html", loader_cls=UnstructuredHTMLLoader)
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")
vectorstore = PineconeVectorStore.from_documents(chunks, embedding=embedding, index_name="coffeeindex", text_key="text", namespace="docs")
```

---

## Module 4: Query Transformations in LangChain

```mermaid
graph TD
    UserQuery["User Input Query"] --> Router{"Transformation Router"}
    Router -->|Paraphrasing| MultiQuery["1. Multi-Query Expansion"]
    Router -->|Filtering| SelfQuery["2. Self-Query Filter Extractor"]
    Router -->|Multi-part| Decomp["3. Sub-Question Decomposition"]
    Router -->|Non-English| Translate["4. Translation"]
    Router -->|Spell-fix| Normalize["5. Normalization"]
    MultiQuery & SelfQuery & Decomp & Translate & Normalize --> Pinecone[("Pinecone DB")]
```

### Self-Query Example
```python
from langchain.chains.query_constructor.base import AttributeInfo
from langchain.retrievers import SelfQueryRetriever

metadata_field_info = [
    AttributeInfo(name="heading_keywords", description="Keywords present in headings", type="list[string]")
]
self_query_retriever = SelfQueryRetriever.from_llm(llm=llm, vectorstore=vectorstore, document_contents="Indian coffee recipes", metadata_field_info=metadata_field_info, enable_limit=True)
```

---

## Module 5: Hybrid Search & Re-Ranking in LangChain

```mermaid
graph TD
    UserQuery["User Query"] --> DenseQuery["1a. Dense Vector Match"]
    UserQuery --> SparseQuery["1b. Sparse Lexical Match"]
    DenseQuery -->|Candidate list 1| Fusion{"2. Ensemble Fusion (alpha)"}
    SparseQuery -->|Candidate list 2| Fusion
    Fusion -->|Merged candidates| Reranker{"3. Reranker Module (Cross-Encoder)"}
    Reranker -->|Re-score pairs| TopN["4. Refined Top-N Context"]
```

### Re-ranking Implementation
```python
from sentence_transformers import CrossEncoder
ce_model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-2-v2")

def rerank_candidates(query: str, retrieved_docs, top_n: int = 8):
    pairs = [(query, doc.page_content) for doc in retrieved_docs]
    scores = ce_model.predict(pairs)
    ranked_docs = sorted(zip(retrieved_docs, scores), key=lambda x: x[1], reverse=True)[:top_n]
    return [doc for doc, _ in ranked_docs]
```

---

## Module 6: Context Preparation & Token Budgeting

```mermaid
graph TD
    RawHits["Raw Retrieved Candidates<br>(k=40)"] --> Dedup{"1. Redundancy Filter"}
    Dedup -->|Remove duplicates| Compress{"2. Contextual Compressor"}
    Compress -->|Extract relevant spans| Reorder{"3. Long-Context Reorder"}
    Reorder -->|Optimized order| Budget{"4. Token Budgeting"}
    Budget -->|Fits| Prompt["Prompt Assembly"]
    Budget -->|Exceeds| Trim["Trim trailing docs"]
```

### Packing & Budgeting Chunks
```python
def enforce_context_budget(documents, max_tokens: int = 1200):
    total_tokens, accepted_docs = 0, []
    for d in documents:
        n = count_tokens(d.page_content)
        if total_tokens + n > max_tokens:
            break
        accepted_docs.append(d)
        total_tokens += n
    return accepted_docs, total_tokens
```

---

## Module 7: Prompt Engineering & Response Verification

```mermaid
graph TD
    UserQ["User Query"] --> DraftPrompt["1. Assemble Prompt Template"]
    DraftPrompt --> LLM_Draft["2. Draft Answer Generator"]
    LLM_Draft -->|Answer| Verifier{"3. Validator Module"}
    Verifier -->|Grounded| Deliver["4a. Deliver Final Answer"]
    Verifier -->|Flawed/Ungrounded| Repair["4b. Trigger Repair Prompt"]
    Repair --> LLM_Repair["5. Regenerate Answer"]
    LLM_Repair --> Deliver
```

### LLM Self-Verifier Definition
```python
verifier_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a strict verifier. Rate DRAFT_ANSWER grounding against CONTEXT. "
               "Return JSON with keys: `supported` (bool), `problems` (list), `needs_repair` (bool)."),
    ("system", "CONTEXT:\n{context}"),
    ("human", "QUESTION:\n{question}\n\nDRAFT_ANSWER:\n{answer}\n\n{format_instructions}")
])
```

---

## Module 8: LangChain Memory RAG Pipeline

```mermaid
flowchart TD
    UserQuery["User Query"] --> BaseChain["1. Core LCEL Chain Wrapper"]
    BaseChain -->|session_id| HistoryManager["2. History Store (RunnableWithMessageHistory)"]
    HistoryManager -->|Prior turns| ChatHistory[("In-Memory Chat History")]
    UserQuery -->|Query Vector| PineconeSearch["3. Pinecone Retrieval"]
    PineconeSearch -->|Top-k Docs| PromptFormatter["4. Prompt Formatter"]
    ChatHistory & UserQuery --> PromptFormatter
    PromptFormatter -->|Prompt| GeminiLLM["5. Model Generator"]
    GeminiLLM -->|Response| Response["Output Answer"]
    Response & UserQuery -->|Append| ChatHistory
```

### Run turn with History
```python
from langchain_core.runnables.history import RunnableWithMessageHistory

# Chain assembly with history wrapper
chain_with_history = RunnableWithMessageHistory(
    base_chain,
    get_session_history,
    input_messages_key="query",
    history_messages_key="history"
)
```

---

## Module 9: Self-Adaptive RAG in LangChain

```mermaid
graph TD
    UserQuery["User Query"] --> Planner["1. Planner Module"]
    Planner -->|Compare/Broad| BroadPlan["Set Plan: k0=40, top_m=12, compress=True"]
    Planner -->|Numeric/Factual| NumPlan["Set Plan: k0=24, top_m=8, compress=False"]
    Planner -->|Standard| StdPlan["Set Plan: k0=32, top_m=10, compress=True"]
    BroadPlan & NumPlan & StdPlan --> Retrieval["2. Candidate Retrieval"]
    Retrieval --> Rerank["3. Reranker"]
    Rerank --> LLM_Compress["4. Compressor"]
    LLM_Compress --> BudgetPack["5. Budget Packing"]
    BudgetPack --> LLM_Answer["6. LLM Generator"]
    LLM_Answer --> Verifier{"7. Verifier & Confidence"}
    Verifier -->|Grounded| Deliver["8. Deliver Response"]
    Verifier -->|Low confidence| Retry{"9. Trigger Retry"}
    Retry -->|k0+24, no compress| Retrieval
```

### Adaptive Retry Logic
```python
def adaptive_answer(q: str):
    plan = plan_query(q)
    ctx, ans, conf, issues = answer_once(q, plan)
    
    if conf < 0.5 or "I don't know" in ans:
        widened_plan = Plan(
            k0=plan.k0 + 24, top_m=min(plan.top_m + 4, plan.k0 + 24),
            use_rerank=True, use_compress=False, budget_tokens=plan.budget_tokens + 600,
            per_doc_cap=plan.per_doc_cap
        )
        ctx2, ans2, conf2, issues2 = answer_once(q, widened_plan)
        if conf2 >= conf:
            return widened_plan, ctx2, ans2, conf2, issues2
    return plan, ctx, ans, conf, issues
```

---

## Module 10: Conclusion
Production-grade LangChain applications leverage layers of abstractions—document connection, re-ranking, token estimation, state validation, and retry execution policies—to make LLM products robust, citable, and highly reliable.