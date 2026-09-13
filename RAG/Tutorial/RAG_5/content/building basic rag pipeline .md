# Master Guide: Building a Basic RAG Pipeline & Its Advanced Variants

Welcome to the comprehensive master guide on Retrieval-Augmented Generation (RAG). By the end of this guide, you will be able to:
1. **Differentiate** between core RAG variants (Basic, Memory, Branched, Adaptive, Corrective, and Self-RAG) and explain why each exists.
2. **Identify** which RAG strategy is most suitable for different real-world industry scenarios.
3. **Understand** the data flows, architectures, and implementations of each variant with clean code blocks and module-wise block diagrams.

---

## Table of Contents
- [Module 1: Building a Basic RAG Pipeline](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/01_basic_rag.md)
- [Module 2: Prompt Templating for RAG Pipelines](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/02_prompt_templates.md)
- [Module 3: LLM Calls and Memory in RAG Pipelines](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/03_llm_calls_and_memory.md)
- [Module 4: Memory-Based RAG Implementation](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/04_memory_based_rag.md)
- [Module 5: Intent-Based Branched RAG](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/05_branched_rag.md)
- [Module 6: Runtime Adaptive RAG](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/06_adaptive_rag.md)
- [Module 7: Corrective RAG (Self-Healing Pipelines)](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/07_corrective_rag.md)
- [Module 8: Self-RAG (Self-Reflective Pipelines)](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/08_self_rag.md)
- [Module 9: Summary & Multimodal RAG](file:///C:/Rajesh/Aprompt%20Engineering/RAG/Tutorial/RAG_5/content/09_summary_and_multimodal_rag.md)

---

## Module 1: Building a Basic RAG Pipeline

### 1. Pipeline Architecture (Module-Wise Block Diagram)
```mermaid
graph TD
    UserQuery["User Query (Text)"] -->|Input| Embedder["1. Embedding Module<br>(sentence-transformers)"]
    Embedder -->|Query Vector| Pinecone["2. Vector DB Retrieval Module<br>(Pinecone Vector Index)"]
    Pinecone -->|Retrieve Top-k Context Docs| PromptBuilder["3. Prompt Construction Module<br>(Context + Template)"]
    UserQuery -->|Insert Query| PromptBuilder
    PromptBuilder -->|Formatted Prompt| GeminiLLM["4. LLM Generation Module<br>(Gemini-1.5-Flash)"]
    GeminiLLM -->|Generate Response| FinalAnswer["Answer Response"]

    style UserQuery fill:#f9f,stroke:#333,stroke-width:2px
    style Pinecone fill:#bbf,stroke:#333,stroke-width:2px
    style GeminiLLM fill:#bfb,stroke:#333,stroke-width:2px
    style FinalAnswer fill:#fbb,stroke:#333,stroke-width:2px
```

### 2. From Index to Question Answering
Once documents are embedded and stored in Pinecone, the next step is to make the index useful. A RAG pipeline retrieves relevant pieces of text and passes them to a Large Language Model (LLM), which then produces a grounded response.

### 3. Implementation Walkthrough
```python
import os
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

# 1. Retrieval from Pinecone
model = SentenceTransformer("paraphrase-MiniLM-L6-v2")
pc = Pinecone(api_key=os.environ.get("PINECONE_API_KEY"))
index = pc.Index("coffeeindex")

query = "AI in simulations"
query_embedding = model.encode(query).tolist()

search_results = index.query(
    vector=query_embedding,
    top_k=5,
    include_values=False,
    include_metadata=True,
    filter={"heading_keywords": {"$in": ["ai"]}}
)

contexts = []
for match in search_results["matches"]:
    contexts.append(match['metadata'].get("headings", ""))

# 2. Prompt Template
def build_prompt(query, contexts):
    joined_context = "\n\n".join(contexts)
    return f"""
You are a helpful assistant. Use the following CONTEXT to answer the QUESTION.
If the answer is not in the context, say "I don't know from the provided documents."

CONTEXT:
{joined_context}

QUESTION: {query}
"""

# 3. Calling Gemini LLM
import google.generativeai as genai
with open('gemini_api_key.txt', 'r') as f:
    gemini_key = f.read().strip()
genai.configure(api_key=gemini_key)
model_gemini = genai.GenerativeModel("gemini-1.5-flash")

prompt = build_prompt(query, contexts)
response = model_gemini.generate_content(prompt)
print("Answer:\n", response.text)
```

---

## Module 2: Prompt Templating for RAG Pipelines

### 1. Prompt Injection and Processing Flow
```mermaid
graph LR
    Query["User Query"] --> Format["Template Formatter"]
    Context["Retrieved Context Docs"] --> Format
    YAML["YAML Prompt File<br>(prompts/coffee_rag_template.yaml)"] -->|Load template| Format
    Format -->|Compile Prompt| Prompt["Structured Prompt<br>(Rules + Context + Query)"]
    Prompt --> LLM["LLM (Gemini)"]
    LLM --> Answer["Consistent Answer"]

    style YAML fill:#fcf,stroke:#333,stroke-width:1px
    style Format fill:#ddf,stroke:#333,stroke-width:1px
    style LLM fill:#dfd,stroke:#333,stroke-width:2px
```

### 2. Template File in YAML (`prompts/coffee_rag_template.yaml`)
```yaml
name: coffee_rag_template
description: Template for answering coffee related questions
template: |
  You are a coffee expert assistant. Use the following CONTEXT to answer the QUESTION.
  If the answer is not found, reply: "I don't know from the provided documents."

  QUESTION: {query}

  CONTEXT:
  {context}
```

### 3. Loading and Formatting the YAML Template
```python
import yaml
import google.generativeai as genai

# Load YAML template
with open("prompts/coffee_rag_template.yaml", "r") as f:
    data = yaml.safe_load(f)
template = data["template"]

# Build prompt
prompt = template.format(query=query, context="\n\n".join(contexts))
```

---

## Module 3: LLM Calls and Memory in RAG Pipelines

### 1. Dialogue Memory State Management
Conversations require memory. To achieve this, dialogue history is formatted and appended to the prompt at each turn. The database is still re-queried with the latest user turn, but the history keeps the context alive:

```mermaid
graph TD
    Query["New User Query"] --> Embedder["Embedding Encoder"]
    Embedder -->|Search Docs| PineconeDocs[("Pinecone Namespace: docs")]
    PineconeDocs -->|Context| Formatter["Prompt Template Formatter"]
    
    %% Memory feeds
    History["Conversation History (User + Assistant turns)"] --> Formatter
    Query --> Formatter
    
    Formatter -->|Prompt| LLM["Gemini LLM"]
    LLM --> Answer["Generated Response"]
```

### 2. Dialogue Formatting
It is critical to clearly label who said what to prevent instruction confusion:
```text
User: Tell me about Ashwagandha coffee.
Assistant: Ashwagandha coffee is a modern adaptation...
User: Compare it with turmeric latte.
```

---

## Module 4: Memory-Based RAG Implementation

### 1. Dual-Retrieval Module-Wise Architecture
```mermaid
flowchart TD
    UserMsg["User Message (Text)"] --> FactExtractor["1. Fact Extractor Module<br>(Extracts user preference statements)"]
    FactExtractor -->|New Facts Detected| UpsertMemory["2. Memory Upsert Module<br>(Upserts facts to Pinecone 'mem_user_id')"]
    UpsertMemory -.-> MemoryNamespace[("Pinecone DB<br>Namespace: mem_user_id")]
    
    UserMsg --> Embedder["3. Embedding Module<br>(paraphrase-MiniLM-L6-v2)"]
    Embedder -->|Query Vector| DocsSearch["4. Docs Retrieval Module<br>(Query 'docs' namespace)"]
    Embedder -->|Query Vector| MemorySearch["5. Memory Retrieval Module<br>(Query 'mem_user_id' namespace)"]
    
    DocsNamespace[("Pinecone DB<br>Namespace: docs")] -.-> DocsSearch
    MemoryNamespace -.-> MemorySearch
    
    DocsSearch -->|Top-k Docs Context| PromptBuilder["6. Prompt Assembly Module<br>(Fills YAML template)"]
    MemorySearch -->|Top-m Memory Context| PromptBuilder
    UserMsg --> PromptBuilder
    ShortTermMemory[("Short-Term Memory<br>(Conversation History turns)")] -->|Dialogue history| PromptBuilder
    
    PromptBuilder -->|Formatted Prompt| LLM["7. Generation Module<br>(Gemini-1.5-Flash)"]
    LLM -->|Generate Answer| Response["Answer Output"]
    Response -->|Append to history| ShortTermMemory
    UserMsg -->|Append to history| ShortTermMemory
```

### 2. Template File in YAML (`prompts/coffee_memory_rag.yaml`)
```yaml
name: coffee_memory_rag
template: |
  You are a helpful coffee expert. Use CONTEXT and, when useful, RELEVANT_MEMORY to answer the QUESTION.
  If the answer is not in CONTEXT, reply exactly: "I don't know from the provided documents."
  Cite sources by their [DocID].

  Conversation so far:
  {history}

  Relevant memory (facts about this user):
  {memory_block}

  QUESTION: {query}

  CONTEXT (retrieved docs):
  {context_block}
```

### 3. Core Memory Operations
```python
def extract_user_facts(user_text: str):
    pats = [r"\bI (?:like|love|prefer)\b[^.]+", r"\bI (?:avoid|usually|often|am)\b[^.]+", r"\bMy [A-Za-z ]+\b[^.]+"]
    findings = []
    for pat in pats:
        findings += [m.group(0).strip() for m in re.finditer(pat, user_text, flags=re.I)]
    return sorted(set(findings))

def add_memory_facts(facts: list):
    if not facts: return
    vecs = embedder.encode(facts, normalize_embeddings=True).tolist()
    payload = [(f"user_001:{int(time.time())}:{i}", vecs[i], {"fact": f}) for i, f in enumerate(facts)]
    index.upsert(vectors=payload, namespace="mem_user_001")
```

---

## Module 5: Intent-Based Branched RAG

### 1. Routing Flowchart
```mermaid
graph TD
    UserQuery["User Query"] --> Router{"1. Intent Router Module<br>(Lexical/Regex Heuristics)"}
    Router -->|Explain| R_Explain["2a. Retrieval Module (Explain)<br>- k=5 narrative docs<br>- Explain prompt"]
    Router -->|Compare| R_Compare["2b. Retrieval Module (Compare)<br>- k=10 broad docs<br>- Compare prompt"]
    Router -->|Recommend| R_Recommend["2c. Retrieval Module (Recommend)<br>- k=6 docs + Memory DB<br>- Personalization prompt"]
    Router -->|Lookup| R_Lookup["2d. Retrieval Module (Lookup)<br>- k=8 docs + Metadata Keyword filter<br>- Short factual prompt"]

    R_Explain --> LLM["3. LLM Generation Module<br>(Gemini-1.5-Flash)"]
    R_Compare --> LLM
    R_Recommend --> LLM
    R_Lookup --> LLM
    LLM --> Answer["Answer Output"]
```

### 2. Router Implementation
```python
def route_query(q: str) -> str:
    ql = q.lower()
    if re.search(r"\bvs\b|compare|difference between", ql):
        return "compare"
    if re.search(r"\bsuggest|recommend|for me|i prefer|what should i try", ql):
        return "recommend"
    if re.search(r"\b\d+ ?(mg|ml|g|%|minutes|min|ratio|:|°c|celsius)\b", ql):
        return "lookup"
    return "explain"
```

---

## Module 6: Runtime Adaptive RAG

### 1. Adaptive Controller Flowchart
```mermaid
graph TD
    UserQuery["User Query"] --> LexicalSignals["1. Lexical Analyzer<br>(Extract keywords, length, units)"]
    UserQuery --> ProbeRetrieval["2. Wide Probe Retrieval<br>(Query top-12 from Pinecone)"]
    ProbeRetrieval --> SteepnessCalculator["3. Confidence Probe<br>(Calculate score gap: top-1 vs average)"]
    
    LexicalSignals --> PolicyController{"4. Adaptive Policy Controller"}
    SteepnessCalculator --> PolicyController
    
    PolicyController -->|Lite Profile| LiteKnob["Config: k=4, Lite Prompt"]
    PolicyController -->|Standard Profile| StdKnob["Config: k=6, Standard Prompt"]
    PolicyController -->|Deep Profile| DeepKnob["Config: k=10, Deep Prompt"]
    PolicyController -->|Recommend Profile| RecKnob["Config: k=6, Memory DB, Rec Prompt"]

    LiteKnob --> LLM["5. LLM (Gemini)"]
    StdKnob --> LLM
    DeepKnob --> LLM
    RecKnob --> LLM
    LLM --> Response["Adaptive Answer"]
```

### 2. Confidence Probe (Retrieval Steepness)
```python
def probe_retrieval(q: str, top_k: int = 12):
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    res = index.query(vector=qv, top_k=top_k, include_values=False, include_metadata=True, namespace="docs")
    hits = res.get("matches", [])
    scores = [h["score"] for h in hits]
    if not scores: return {"steep": 0.0, "hits": []}
    
    # Calculate gap between top hit and the average of remainder
    steep = scores[0] - (sum(scores[1:]) / max(1, len(scores)-1)) if len(scores) > 1 else scores[0]
    return {"steep": steep, "hits": hits}
```

---

## Module 7: Corrective RAG (Self-Healing Pipelines)

### 1. CRAG Validation Flowchart
```mermaid
flowchart TD
    UserQuery["User Query"] --> InitialRetrieval["1. Initial Retrieval<br>(Dense Vector Search)"]
    InitialRetrieval --> DraftGen["2. Draft Generation Module"]
    DraftGen --> Validator{"3. Validator Module<br>(Evaluates Groundedness & Coverage)"}
    Validator -->|Score >= Threshold| Deliver["4. Final Answer Output"]
    Validator -->|Score < Threshold| RepairRouter{"5. Repair Router Module"}
    
    RepairRouter -->|Recall low| Broaden["6a. Broaden: k depth, relax filters"]
    RepairRouter -->|Noise high| Narrow["6b. Narrow: keyword filters, rerank"]
    RepairRouter -->|Fact mismatch| LexicalSearch["6c. Switch: lexical BM25 search"]
    
    Broaden --> ReGen["7. Re-draft Generation"]
    Narrow --> ReGen
    LexicalSearch --> ReGen
    ReGen --> Validator
```

### 2. Core Heuristics
Corrective RAG applies thresholds to validation metrics (Evidence Adequacy $E$, Faithfulness $F$, Coverage $C$, Rules $R$). If any metric falls below threshold, retrieval is repaired and generation is executed again.

---

## Module 8: Self-RAG (Self-Reflective Pipelines)

### 1. Critique Flowchart
```mermaid
graph TD
    UserQuery["User Query"] --> LLM_Decide{"1. Retrieve Decision Layer<br>(Is external context needed?)"}
    LLM_Decide -->|No| DirectGen["2a. Generate Direct Answer"]
    LLM_Decide -->|Yes| Pinecone["2b. Multi-Doc Retrieval"]
    Pinecone --> SelfCritique["3. Generator Critique Layer<br>(Evaluate all passages)"]
    SelfCritique --> IsGrounded{Is Grounded?}
    IsGrounded -->|Yes| RankPassages["4. Rank & Segment Generator"]
    IsGrounded -->|No| ReRetrieve["5. Expand Search / Re-Retrieve"]
    ReRetrieve --> Pinecone
    RankPassages --> Answer["6. Generate Draft Answer"]
    Answer --> CritiqueFinal{"7. Final Answer Critique"}
    CritiqueFinal -->|Yes| Deliver["Deliver Response"]
    CritiqueFinal -->|No| Answer
```

### 2. Critique and Reflection Tokens
Self-RAG models output structured reflection tokens (like `[Retrieve]`, `[Is-Grounded]`, `[Is-Useful]`) directly inside their generation vocabulary to evaluate and route processing dynamically.

---

## Module 9: Summary & Multimodal RAG

### 1. Multimodal RAG Flowchart
```mermaid
graph TD
    Img["Images / Figures"] --> ImgEnc["CLIP / Vision Encoder"]
    Aud["Audios / Voice Notes"] --> AudEnc["Whisper / Audio Encoder"]
    Doc["Text Documents"] --> DocEnc["Text Encoder"]
    ImgEnc --> MultimodalIndex[("Unified Vector Store")]
    AudEnc --> MultimodalIndex
    DocEnc --> MultimodalIndex

    UserQuery["Multimodal User Query"] --> QueryAlign["Cross-Modal Query Embedder"]
    QueryAlign --> Search["Unified Retrieval Engine"]
    MultimodalIndex -.-> Search
    Search --> Prompter["Context Assembly Module"]
    Prompter --> VLM["VLM Generator Module (Gemini)"]
    VLM --> Answer["Grounded Multimodal Answer"]
```

### 2. Comparative Table of RAG Variants

| RAG Variant | Core Idea | When to Use | Industry Use Cases | Latency / Cost Trade-off |
| :--- | :--- | :--- | :--- | :--- |
| **Basic RAG** | Directly encodes query, searches index, inserts matches into a static prompt template. | Simple search over static files. | FAQ chatbots, internal documentation search. | Low latency, low token cost. |
| **Memory RAG** | Combines doc context with rolling dialogue history and a vector store of long-term user facts. | Personalized, conversational dialogue. | Virtual assistants, healthcare loggers, e-commerce recommenders. | Low-Medium latency, moderate cost. |
| **Branched RAG** | Classifies incoming query intent (regex) to route queries to specialized sub-pipelines. | Heterogeneous query types. | Customer service routers, research comparison engines. | Low-Medium latency, optimized cost. |
| **Adaptive RAG** | Dynamically tunes retrieval depth (k), filters, and prompt style based on query complexity and confidence scores. | Large query loads with varying difficulty. | Enterprise search, cloud debugging assistants. | Highly optimized: cheap for easy, deep for hard. |
| **Corrective RAG** | Validates LLM drafts and repairs retrieval failures (relax filters, change retrievers) in a bounded loop. | High-stakes compliance where hallucinations are unacceptable. | Financial regulatory compliance, medical diagnostic assistance. | High latency (extra validation turns), high cost. |
| **Self-RAG** | The generator LLM outputs critique tokens to decide whether to re-retrieve or rewrite its draft. | Hallucination control without external validation infra. | Educational tutoring bots, autonomous research analysts. | High latency, high cost. |

---

## Final Conclusion
Production-grade RAG pipelines are not single static algorithms, but rather adaptive architectures. Choosing the correct RAG variant is a process of balancing context coverage, response quality, and runtime resource constraints.