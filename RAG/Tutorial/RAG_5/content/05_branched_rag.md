# Module 5: Intent-Based Branched RAG

In this module, we introduce Branched RAG, a pipeline that routes incoming queries into specialized retrieval strategies and prompt templates based on user intent. This strategy improves response accuracy and lowers token costs compared to a one-size-fits-all approach.

---

## 1. Branched RAG Architecture (Flowchart)

Below is the execution flow showing how queries are dynamically routed and processed:

```mermaid
graph TD
    UserQuery["User Query"] --> Router{"1. Intent Router Module<br>(Lexical/Regex Heuristics)"}
    
    %% Branches
    Router -->|Explain Intent| R_Explain["2a. Retrieval Module (Explain)<br>- k=5 narrative docs<br>- Explain prompt"]
    Router -->|Compare Intent| R_Compare["2b. Retrieval Module (Compare)<br>- k=10 broad docs<br>- Compare prompt"]
    Router -->|Recommend Intent| R_Recommend["2c. Retrieval Module (Recommend)<br>- k=6 docs + Memory DB<br>- Personalization prompt"]
    Router -->|Lookup Intent| R_Lookup["2d. Retrieval Module (Lookup)<br>- k=8 docs + Metadata Keyword filter<br>- Short factual prompt"]

    %% Prompts
    R_Explain --> LLM["3. LLM Generation Module<br>(Gemini-1.5-Flash)"]
    R_Compare --> LLM
    R_Recommend --> LLM
    R_Lookup --> LLM
    
    LLM --> Answer["Answer Output"]
```

---

## 2. Intent Routing Heuristics

Rather than using a heavy, high-latency LLM to classify user queries, Branched RAG uses lightweight and transparent regex rules to instantly classify query intent:
1. **Compare**: Matches comparisons ("vs", "compare", "difference between").
2. **Recommend**: Matches preference requests ("suggest", "recommend", "prefer", "what should I try").
3. **Lookup**: Matches factual requests with units, times, or ratios ("mg", "ml", "grams", "minutes", "ratio", "°C").
4. **Explain**: Standard fallback for definitions or general explanations ("what is", "tell me about", "benefits").

---

## 3. Branch Prompt Templates (YAML)

Each branch uses a specialized prompt template, which we keep in separate files under `prompts/` to maintain clean code:

### 3.1 prompts/branch_explain.yaml
```yaml
name: branch_explain
template: |
  You are a coffee expert. Answer the QUESTION using only CONTEXT. If missing, say:
  "I don't know from the provided documents." Cite sources as [DocID].

  Conversation so far:
  {history}

  QUESTION:
  {query}

  CONTEXT:
  {context_block}
```

### 3.2 prompts/branch_compare.yaml
```yaml
name: branch_compare
template: |
  You are a coffee expert. Compare the two items in the QUESTION using only CONTEXT.
  Structure as short bullets: similarities, differences, and a brief verdict.
  If info is missing, say so. Cite sources as [DocID].

  Conversation so far:
  {history}

  QUESTION:
  {query}

  CONTEXT:
  {context}
```

### 3.3 prompts/branch_recommend.yaml
```yaml
name: branch_recommend
template: |
  You are a coffee expert. Make a personalized recommendation based on RELEVANT_MEMORY, supported by CONTEXT.
  If insufficient, ask a brief clarifying question.
  Cite sources as [DocID].

  Conversation so far:
  {history}

  Relevant memory (facts about this user):
  {memory_block}

  QUESTION:
  {query}

  CONTEXT:
  {context}
```

### 3.4 prompts/branch_lookup.yaml
```yaml
name: branch_lookup
template: |
  You are a precise assistant. Extract the specific fact(s) asked in the QUESTION using only CONTEXT.
  If not present, reply exactly: "I don't know from the provided documents."
  Cite sources as [DocID].
  Keep it under 80 words.

  Conversation so far:
  {history}

  QUESTION:
  {query}

  CONTEXT:
  {context}
```

---

## 4. Python Implementation (branched_rag.py)

Below is the complete implementation code for the router, specialized retrievers, and prompt orchestrators:

```python
import os
import re
import time
import yaml
from typing import List, Dict
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

# Setup API keys and clients
with open('api_key.txt', 'r') as f:
    PINECONE_API_KEY = f.read().strip()
with open('gemini_api_key.txt', 'r') as f:
    GEMINI_API_KEY = f.read().strip()

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index("coffeeindex")

DOCS_NS = "docs"
MEM_NS = "mem_user_001"

embedder = SentenceTransformer("paraphrase-MiniLM-L6-v2")

import google.generativeai as genai
genai.configure(api_key=GEMINI_API_KEY)
llm = genai.GenerativeModel("gemini-1.5-flash")

# 1. Router Logic
def route_query(q: str) -> str:
    ql = q.lower()
    if re.search(r"\bvs\b|compare|difference between", ql):
        return "compare"
    if re.search(r"\bsuggest|recommend|for me|i prefer|i like|what should i try", ql):
        return "recommend"
    if re.search(r"\b\d+ ?(mg|ml|g|%|minutes|min|ratio|:|°c|celsius)\b", ql):
        return "lookup"
    if re.search(r"\bwhat is|tell me about|benefits of|overview of|explain\b", ql):
        return "explain"
    return "explain"

# 2. Retrieval Helpers
def embed(text: str) -> List[float]:
    return embedder.encode([text], normalize_embeddings=True)[0].tolist()

def retrieve_docs(query_text: str, k: int = 5, keywords=None) -> List[Dict]:
    vec = embed(query_text)
    filt = {"heading_keywords": {"$in": [kw.lower() for kw in keywords]}} if keywords else None
    res = index.query(
        vector=vec, 
        top_k=k, 
        include_values=False, 
        include_metadata=True,
        namespace=DOCS_NS, 
        filter=filt
    )
    return res.get("matches", [])

def retrieve_for_explain(q: str):
    return retrieve_docs(q, k=5)

def retrieve_for_compare(q: str):
    return retrieve_docs(q, k=10)

def retrieve_for_recommend(q: str):
    return retrieve_docs(q, k=6)

def retrieve_for_lookup(q: str):
    kws = re.findall(r"[A-Za-z][A-Za-z\-]+", q)
    hits = retrieve_docs(q, k=8, keywords=kws[:6])
    if not hits:
        hits = retrieve_docs(q, k=8)
    return hits

# 3. Loading Prompts
TEMPLATE_PATHS = {
    "explain":   "prompts/branch_explain.yaml",
    "compare":   "prompts/branch_compare.yaml",
    "recommend": "prompts/branch_recommend.yaml",
    "lookup":    "prompts/branch_lookup.yaml",
}

def load_template(branch: str) -> str:
    with open(TEMPLATE_PATHS[branch], "r", encoding="utf-8") as f:
        return yaml.safe_load(f)["template"]

# Formatting Helpers
def format_history(history):
    if not history: 
        return "None"
    return "\n".join(f"{'User' if h['role']=='user' else 'Assistant'}: {h['content']}" for h in history)

def format_context(hits):
    if not hits: 
        return "None"
    lines = []
    for h in hits:
        doc_id = h.get("id","")
        meta = h.get("metadata",{})
        title = meta.get("title") or meta.get("file_name") or "Untitled"
        lines.append(f"[{doc_id}] {title}")
    return "\n".join(lines)

def format_memory(mem_hits):
    if not mem_hits: 
        return "None"
    return "\n".join(f"- {h['metadata'].get('fact','')}" for h in mem_hits)

# Memory Retrieval (reused from Memory RAG)
def retrieve_memory(q: str, k: int = 3):
    vec = embed(q)
    res = index.query(vector=vec, top_k=k, include_values=False, include_metadata=True, namespace=MEM_NS)
    return res.get("matches", [])

# 4. Orchestration Turn
history = []

def branched_rag_turn(user_text: str) -> str:
    branch = route_query(user_text)
    
    # In a full setup, we would also run extract/add memory facts if new preferences are stated.
    
    if branch == "explain":
        doc_hits = retrieve_for_explain(user_text)
        tpl = load_template("explain")
        prompt = tpl.format(history=format_history(history), query=user_text, context_block=format_context(doc_hits))
    elif branch == "compare":
        doc_hits = retrieve_for_compare(user_text)
        tpl = load_template("compare")
        prompt = tpl.format(history=format_history(history), query=user_text, context=format_context(doc_hits))
    elif branch == "recommend":
        doc_hits = retrieve_for_recommend(user_text)
        mem_hits = retrieve_memory(user_text, k=3)
        tpl = load_template("recommend")
        prompt = tpl.format(history=format_history(history), query=user_text, context=format_context(doc_hits), memory_block=format_memory(mem_hits))
    elif branch == "lookup":
        doc_hits = retrieve_for_lookup(user_text)
        tpl = load_template("lookup")
        prompt = tpl.format(history=format_history(history), query=user_text, context=format_context(doc_hits))
    else:
        doc_hits = retrieve_for_explain(user_text)
        tpl = load_template("explain")
        prompt = tpl.format(history=format_history(history), query=user_text, context_block=format_context(doc_hits))

    resp = llm.generate_content(prompt)
    answer = getattr(resp, "text", "").strip()

    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": answer})

    print(f"[Branch: {branch}] | Top docs: {[h['id'] for h in doc_hits[:3]]}")
    print(answer, "\n")
    return answer

if __name__ == "__main__":
    print("Branched RAG. Type 'exit' to quit.\n")
    while True:
        q = input("You: ").strip()
        if q.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not q:
            continue
        _ = branched_rag_turn(q)
```
