# Module 4: Memory-Based RAG Implementation

In this module, we build a conversational, memory-based RAG pipeline that combines two kinds of context on every turn:
1. **Short-Term Memory**: The rolling conversation dialogue history (kept in-memory as a list of turns).
2. **Long-Term Memory**: A vector store of user preferences and facts (e.g., "prefers low-caffeine drinks"), retrieved and stored dynamically in a separate Pinecone namespace.

---

## 1. Dual-Retrieval Module-Wise Architecture

Below is the module-wise block diagram illustrating the execution flow for each turn of a Memory-Based RAG system:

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

---

## 2. Project Layout

To build a professional RAG pipeline, we separate our prompt files from the core logic:

```text
project/
  prompts/
    coffee_memory_rag.yaml   # Prompt template file
  api_key.txt                # Pinecone API Key
  gemini_api_key.txt         # Gemini API Key
  memory_rag.py              # Implementation script
  coffee_pages/              # Directory containing HTML documents to ingest
```

---

## 3. Prompt Template (prompts/coffee_memory_rag.yaml)

Create this YAML prompt file:

```yaml
name: coffee_memory_rag
description: Prompt for a memory-based RAG over coffee documents
template: |
  You are a helpful coffee expert. Use CONTEXT and, when useful, RELEVANT_MEMORY to answer the QUESTION.
  If the answer is not in CONTEXT, reply exactly: "I don't know from the provided documents."
  Do not invent sources. Cite sources by their [DocID] when you use them.

  Conversation so far:
  {history}

  Relevant memory (facts about this user):
  {memory_block}

  QUESTION:
  {query}

  CONTEXT (retrieved docs):
  {context_block}
```

---

## 4. Full Python Implementation (memory_rag.py)

Here is the complete, cleaned code for the Memory-based RAG pipeline. It removes page numbers and contains clean functions for ingestion, fact extraction, and querying.

### 4.1 Ingestion & Services Setup

```python
import os
import re
import time
import yaml
from pathlib import Path
from typing import List, Dict, Tuple
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone, ServerlessSpec
import google.generativeai as genai

# 1. Read API keys
with open('api_key.txt', 'r') as f:
    PINECONE_API_KEY = f.read().strip()

with open('gemini_api_key.txt', 'r') as f:
    GEMINI_API_KEY = f.read().strip()

# 2. Initialize Pinecone and Models
pc = Pinecone(api_key=PINECONE_API_KEY)
INDEX_NAME = "coffeeindex"
REGION = "us-east-1"
DIM = 384

# Create Pinecone Index if it doesn't exist
existing_indexes = [d["name"] for d in pc.list_indexes()]
if INDEX_NAME not in existing_indexes:
    pc.create_index(
        name=INDEX_NAME,
        dimension=DIM,
        metric='cosine',
        spec=ServerlessSpec(cloud='aws', region=REGION)
    )

index = pc.Index(INDEX_NAME)

# Namespaces Setup
DOCS_NS = "docs"
USER_ID = "user_001"
MEM_NS = f"mem_{USER_ID}"

# Models Setup
embedder = SentenceTransformer("paraphrase-MiniLM-L6-v2")
genai.configure(api_key=GEMINI_API_KEY)
llm = genai.GenerativeModel("gemini-1.5-flash")

# Load prompt template from YAML
def load_prompt_template(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["template"]

PROMPT_TEMPLATE = load_prompt_template("prompts/coffee_memory_rag.yaml")
```

### 4.2 Document Ingestion from HTML

```python
def extract_heading_keywords(headings: List[str]) -> List[str]:
    # Basic tokenization and keyword extraction
    toks = []
    for h in headings:
        toks += re.findall(r"[A-Za-z][A-Za-z\-]+", h)
    return sorted({t.lower() for t in toks})

def upsert_docs_from_html(directory: Path) -> int:
    pairs = []
    if not directory.exists():
        print(f"Directory {directory} does not exist. Skipping ingestion.")
        return 0
        
    for fp in directory.glob("*.html"):
        raw = fp.read_text(encoding="utf-8")
        soup = BeautifulSoup(raw, "html.parser")

        # 1) Extract readable text
        page_text = soup.get_text(" ", strip=True)

        # 2) Build an embedding vector
        vec = embedder.encode([page_text], normalize_embeddings=True)[0].tolist()

        # 3) Derive metadata for later filtering and citations
        headings = [h.get_text(" ", strip=True) for h in soup.find_all(['h1','h2','h3','h4','h5','h6'])]
        meta = {
            "file_name": fp.name,
            "title": headings[0] if headings else fp.stem,
            "headings": " | ".join(headings[:12]) if headings else "",
            "heading_keywords": extract_heading_keywords(headings),
            "ts": int(time.time())
        }

        # 4) Prepare Pinecone vector tuple (id, vector, metadata)
        doc_id = fp.stem
        pairs.append((doc_id, vec, meta))

    if pairs:
        index.upsert(vectors=pairs, namespace=DOCS_NS)
    return len(pairs)
```

### 4.3 Long-Term Memory Storage and Retrieval

```python
def extract_user_facts(user_text: str) -> List[str]:
    """
    Demo-only extractor using regular expressions to capture preferences.
    In production, replace with an LLM prompt returning structured JSON.
    """
    pats = [
        r"\bI (?:like|love|prefer)\b[^.]+",
        r"\bI (?:avoid|usually|often|am)\b[^.]+",
        r"\bMy [A-Za-z ]+\b[^.]+"
    ]
    findings = []
    for pat in pats:
        findings += [m.group(0).strip() for m in re.finditer(pat, user_text, flags=re.I)]
    return sorted(set(findings))

def add_memory_facts(facts: List[str]) -> None:
    if not facts:
        return
    vecs = embedder.encode(facts, normalize_embeddings=True).tolist()
    now = int(time.time())
    payload = []
    for i, fact in enumerate(facts):
        vid = f"{USER_ID}:{now}:{i}"
        meta = {"fact": fact, "user_id": USER_ID, "ts": now}
        payload.append((vid, vecs[i], meta))
    index.upsert(vectors=payload, namespace=MEM_NS)

def retrieve_memory(query_text: str, k: int = 3) -> List[Dict]:
    qv = embedder.encode([query_text], normalize_embeddings=True)[0].tolist()
    res = index.query(
        vector=qv, 
        top_k=k, 
        include_values=False, 
        include_metadata=True, 
        namespace=MEM_NS
    )
    return res.get("matches", [])
```

### 4.4 In-Turn RAG Execution and Formatting

```python
def retrieve_docs(query_text: str, k: int = 5, keywords: List[str] = None) -> List[Dict]:
    qv = embedder.encode([query_text], normalize_embeddings=True)[0].tolist()
    filt = {"heading_keywords": {"$in": [kw.lower() for kw in keywords]}} if keywords else None
    res = index.query(
        vector=qv, 
        top_k=k, 
        include_values=False, 
        include_metadata=True,
        namespace=DOCS_NS, 
        filter=filt
    )
    return res.get("matches", [])

def format_history(history: List[Dict]) -> str:
    if not history: 
        return "None"
    return "\n".join(
        f"{'User' if t['role']=='user' else 'Assistant'}: {t['content']}"
        for t in history
    )

def format_memory(mem_hits: List[Dict]) -> str:
    if not mem_hits: 
        return "None"
    return "\n".join(f"- {h['metadata'].get('fact','')}" for h in mem_hits)

def format_context(doc_hits: List[Dict]) -> str:
    if not doc_hits: 
        return "None"
    lines = []
    for h in doc_hits:
        doc_id = h.get("id", "")
        meta = h.get("metadata", {})
        title = meta.get("title") or meta.get("file_name") or "Untitled"
        lines.append(f"[{doc_id}] {title}")
    return "\n".join(lines)

def build_prompt(query: str, history: List[Dict], doc_hits: List[Dict], mem_hits: List[Dict]) -> str:
    return PROMPT_TEMPLATE.format(
        history=format_history(history),
        memory_block=format_memory(mem_hits),
        query=query,
        context_block=format_context(doc_hits)
    )

history: List[Dict] = []

def rag_turn(user_text: str, k_docs: int = 5, k_mem: int = 3, keywords: List[str] = None) -> str:
    # 1) Long-term memory extraction and update
    new_facts = extract_user_facts(user_text)
    add_memory_facts(new_facts)

    # 2) Retrieval from documents and long-term memory
    doc_hits = retrieve_docs(user_text, k=k_docs, keywords=keywords)
    mem_hits = retrieve_memory(user_text, k=k_mem)

    # 3) Build Prompt using prompt template
    prompt = build_prompt(user_text, history, doc_hits, mem_hits)

    # 4) LLM Generation
    resp = llm.generate_content(prompt)
    answer = getattr(resp, "text", "").strip()

    # 5) Short-term memory update (conversation history)
    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": answer})

    # 6) Execution Trace
    print("---- DOCS ----")
    for h in doc_hits:
        title = h["metadata"].get("title") or h["metadata"].get("file_name")
        print(f"{h['id']} | Score: {h['score']:.3f} -- {title}")
    print("---- MEMORY ----")
    for h in mem_hits:
        print("-", h["metadata"]["fact"])
    print("---- ANSWER ----")
    print(answer, "\n")

    return answer
```

### 4.5 Interactive Conversation Loop

```python
if __name__ == "__main__":
    # Ingest docs once at start
    html_dir = Path("coffee_pages")
    indexed = upsert_docs_from_html(html_dir)
    if indexed > 0:
        print(f"Indexed {indexed} HTML pages into namespace '{DOCS_NS}'.")

    print("\nCoffee Memory-RAG. Type 'exit' to quit.\n")
    while True:
        q = input("You: ").strip()
        if q.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not q:
            continue
        _ = rag_turn(q)
```

---

## 5. Extensions for Homework

1. **Chunking & Snippets**: Split HTML pages into paragraphs/sentences before embedding, store exact text snippets in metadata, and show the matching snippet underneath each source.
2. **LLM-Based Memory Extraction**: Replace the regular expression fact extractor with a small, specialized LLM prompt that outputs user facts in structured JSON: `{preference, value, evidence, ts}`.
3. **History Summarization**: Avoid running out of context window space by summarizing the conversation history after N turns and replacing the detailed log with the summary.
4. **Caching**: Store frequent queries and their answers to bypass Pinecone and Gemini, reducing latency and costs.
