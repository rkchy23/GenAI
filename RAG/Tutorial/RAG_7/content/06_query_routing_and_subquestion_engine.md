# Module 6: Query Routing & Sub-Question Engine

In this module, we examine two advanced query execution engines in LlamaIndex: **RouterQueryEngine** (for intelligent query dispatching) and **SubQuestionQueryEngine** (for multi-part query decomposition).

---

## 1. Query Routing with `RouterQueryEngine`

When building RAG systems over diverse data sources (e.g., health specs vs. brewing recipes, or vector stores vs. keyword indices), sending every query to all backends creates unnecessary latency and cost.

The `RouterQueryEngine` uses an LLM selector (`LLMSingleSelector` or `LLMMultiSelector`) to inspect incoming user questions, evaluate tool metadata descriptions, and route queries strictly to the most relevant query engine.

```mermaid
graph TD
    UserQ["User Query: 'Find exact heading ashwagandha'"] --> Router{"RouterQueryEngine<br>(LLMSingleSelector)"}
    Router -->|Evaluates Tool Descriptions| Decision{"Select Best Tool"}
    Decision -->|Matches Keyword Metadata| ToolKW["Keyword Lookup Tool<br>(PDF Inverted Index)"]
    Decision -->|Matches Semantic Metadata| ToolVector["Semantic Vector Tool<br>(Pinecone DB)"]
    ToolKW --> Answer[Executes & Synthesizes Answer]
```

### Python Implementation: Setting Up Query Engine Tools & Router

```python
import os
from llama_index.core import Settings, VectorStoreIndex, KeywordTableIndex, SimpleDirectoryReader
from llama_index.core.tools import QueryEngineTool, ToolMetadata
from llama_index.core.selectors import LLMSingleSelector
from llama_index.core.query_engine import RouterQueryEngine

# 1. Prepare Base Query Engines
docs = SimpleDirectoryReader("./coffee_docs", required_exts=[".pdf"]).load_data()
kw_idx = KeywordTableIndex.from_documents(docs)
sem_idx = VectorStoreIndex.from_documents(docs)

qe_sem = sem_idx.as_query_engine(similarity_top_k=5, response_mode="compact")
qe_kw  = kw_idx.as_query_engine(response_mode="compact")

# 2. Package Query Engines as Tools with Explicit Metadata
tools = [
    QueryEngineTool(
        query_engine=qe_sem,
        metadata=ToolMetadata(name="semantic_tool", description="Useful for general semantic coffee queries, brewing concepts, and health benefits.")
    ),
    QueryEngineTool(
        query_engine=qe_kw,
        metadata=ToolMetadata(name="keyword_tool", description="Useful for exact term matching, searching headings, titles, or specific plant names like Ashwagandha.")
    )
]

# 3. Create Router Query Engine
router = RouterQueryEngine.from_defaults(
    query_engine_tools=tools,
    selector=LLMSingleSelector.from_defaults(llm=Settings.llm)
)

# Execution
res1 = router.query("Find entries mentioning Ashwagandha in headings.")  # Routes to keyword_tool
res2 = router.query("What drink provides calming effects?")               # Routes to semantic_tool
```

---

## 2. Multi-Part Queries with `SubQuestionQueryEngine`

Standard retrieval fails on complex comparative questions like *"Compare turmeric coffee vs saffron coffee and give a verdict"* because a single embedding search cannot adequately capture both distinct sub-topics.

The `SubQuestionQueryEngine` solves this by breaking complex input into independent sub-questions, routing each sub-question to the appropriate tool, and synthesizing a final unified answer.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant SubQ as SubQuestionQueryEngine
    participant Tool1 as Semantic Tool
    participant Tool2 as Keyword Tool
    participant LLM as Gemini LLM Synthesizer

    User->>SubQ: "Compare turmeric coffee vs saffron coffee"
    SubQ->>SubQ: Generate Sub-Questions:<br>1. "What are benefits of turmeric coffee?"<br>2. "What are benefits of saffron coffee?"
    SubQ->>Tool1: Query Sub-Question 1
    Tool1-->>SubQ: Sub-Answer 1 Context
    SubQ->>Tool1: Query Sub-Question 2
    Tool1-->>SubQ: Sub-Answer 2 Context
    SubQ->>LLM: Combine Sub-Answers + Synthesize Comparison
    LLM-->>User: Final Comprehensive Comparative Answer
```

### Python Implementation: Sub-Question Query Engine

```python
from llama_index.core.query_engine import SubQuestionQueryEngine

# Construct SubQuestion Engine over registered tools
subq_engine = SubQuestionQueryEngine.from_defaults(
    query_engine_tools=tools,
    llm=Settings.llm
)

# Execute comparative query
response = subq_engine.query("Compare turmeric coffee vs saffron coffee and provide a short verdict.")
print("Final Synthesis:\n", response)
```
