# Module 6: Runtime Adaptive RAG

In this module, we explore Adaptive RAG. Unlike Branched RAG which routes strictly by user intent, Adaptive RAG continuously monitors signals at runtime—such as query complexity and retrieval confidence (health)—to dynamically tune pipeline parameters (like top-k, metadata filters, prompt complexity, and memory inclusion).

---

## 1. Adaptive RAG Architecture (Flowchart)

Below is the flowchart representing how Adaptive RAG analyzes query difficulty and retrieval confidence to configure the generation pipeline:

```mermaid
graph TD
    UserQuery["User Query"] --> LexicalSignals["1. Lexical Analyzer<br>(Extract keywords, length, units)"]
    UserQuery --> ProbeRetrieval["2. Wide Probe Retrieval<br>(Query top-12 from Pinecone)"]
    
    ProbeRetrieval --> SteepnessCalculator["3. Confidence Probe<br>(Calculate score gap: top-1 vs average)"]
    
    LexicalSignals --> PolicyController{"4. Adaptive Policy Controller"}
    SteepnessCalculator --> PolicyController
    
    %% Knobs tuned
    PolicyController -->|Lite Profile| LiteKnob["Config: k=4, Lite Prompt<br>(For short, precise queries)"]
    PolicyController -->|Standard Profile| StdKnob["Config: k=6, Standard Prompt<br>(For general queries)"]
    PolicyController -->|Deep Profile| DeepKnob["Config: k=10, Deep Prompt<br>(For complex/ambiguous/flat scores)"]
    PolicyController -->|Recommend Profile| RecKnob["Config: k=6, Memory DB, Rec Prompt<br>(For personalized queries)"]

    LiteKnob --> LLM["5. LLM (Gemini)"]
    StdKnob --> LLM
    DeepKnob --> LLM
    RecKnob --> LLM

    LLM --> Response["Adaptive Answer"]
```

---

## 2. Reading Runtime Signals

Adaptive RAG reads two primary types of signals to configure the pipeline:
1. **Lexical Signals**: Inspects query token count, question words ("why", "how"), and metric values (units like ml, mg, Celsius).
2. **Retrieval Health (Steepness)**: Measures the confidence of the vector database. We run a wide initial query (e.g., $k=12$). If the top-1 result has a score much higher than the average of the remaining matches, the retrieval is **steep** (high confidence). If the scores are flat and close together, the query is **ambiguous** (low confidence), which triggers a deeper retrieval.

---

## 3. YAML Prompt Templates (prompts/)

Create the following files under your prompts folder:

### 3.1 prompts/adaptive_lite.yaml
```yaml
name: adaptive_lite
template: |
  You are a coffee expert. Answer the QUESTION using only CONTEXT.
  Keep it under 80 words. If missing, reply exactly:
  "I don't know from the provided documents." Cite sources as [DocID].

  Conversation so far:
  {history}

  QUESTION:
  {query}

  CONTEXT:
  {context}
```

### 3.2 prompts/adaptive_standard.yaml
```yaml
name: adaptive_standard
template: |
  You are a coffee expert. Provide a concise answer to the QUESTION using only CONTEXT.
  Cite sources as [DocID].

  Conversation so far:
  {history}

  QUESTION:
  {query}

  CONTEXT:
  {context}
```

### 3.3 prompts/adaptive_deep.yaml
```yaml
name: adaptive_deep
template: |
  You are a coffee expert. Provide a thorough, well-structured answer using only CONTEXT.
  If evidence is weak, say what is missing. Cite sources as [DocID].

  Conversation so far:
  {history}

  QUESTION:
  {query}

  CONTEXT:
  {context}
```

### 3.4 prompts/adaptive_recommend.yaml
```yaml
name: adaptive_recommend
template: |
  You are a coffee expert. Make a personalized recommendation based on RELEVANT_MEMORY, supported strictly by CONTEXT.
  If insufficient, ask one brief clarifying question.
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

---

## 4. Python Implementation (adaptive_rag.py)

Below is the complete implementation code for the runtime adaptive controller:

```python
import os
import re
import time
import yaml
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

# Clients setup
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

# Load YAML Templates
TPLS = {
    "lite":      "prompts/adaptive_lite.yaml",
    "standard":  "prompts/adaptive_standard.yaml",
    "deep":      "prompts/adaptive_deep.yaml",
    "recommend": "prompts/adaptive_recommend.yaml",
}

def load_template(key: str) -> str:
    with open(TPLS[key], "r", encoding="utf-8") as f:
        return yaml.safe_load(f)["template"]

# Signal Detectors
def lexical_signals(q: str) -> dict:
    ql = q.lower()
    return {
        "is_compare": bool(re.search(r"\bvs\b|compare|difference between", ql)),
        "is_recommend": bool(re.search(r"\bsuggest|recommend|for me|i prefer|what should i try", ql)),
        "has_units": bool(re.search(r"\b\d+ ?(mg|ml|g|%|minutes|min|ratio|:|°c|celsius)\b", ql)),
        "is_why_how": bool(re.search(r"\bwhy|how\b", ql)),
        "len_tokens": len(re.findall(r"[A-Za-z0-9\-]+", ql)),
    }

def probe_retrieval(q: str, top_k: int = 12):
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    res = index.query(vector=qv, top_k=top_k, include_values=False, include_metadata=True, namespace=DOCS_NS)
    hits = res.get("matches", [])
    scores = [h["score"] for h in hits] if hits else []
    if not scores: 
        return {"hits": [], "scores": [], "steep": 0.0, "mean": 0.0}
    # Steepness: top-1 minus the average of the remaining matches
    steep = scores[0] - (sum(scores[1:]) / max(1, len(scores)-1)) if len(scores) > 1 else scores[0]
    return {"hits": hits, "scores": scores, "steep": steep, "mean": sum(scores)/len(scores)}

# Policy Controller
def choose_profile(q: str) -> dict:
    sig = lexical_signals(q)
    prb = probe_retrieval(q, top_k=12)

    profile = "standard"
    k_final = 6
    use_memory = False
    template_key = "standard"

    # Rule 1: Easy Factual queries (short + units OR very steep score distribution)
    if sig["has_units"] or (sig["len_tokens"] < 6 and prb["steep"] > 0.05):
        profile = "lite"
        k_final = 4
        template_key = "lite"

    # Rule 2: Compare/Explaining questions need deeper contexts
    elif sig["is_compare"] or sig["is_why_how"]:
        profile = "deep"
        k_final = 10
        template_key = "deep"

    # Rule 3: Recommendation requests fetch Memory namespace
    if sig["is_recommend"]:
        profile = "recommend"
        k_final = 6
        use_memory = True
        template_key = "recommend"

    # Rule 4: Ambiguous retrieval (flat confidence curve) -> deepen to gather more contexts
    if prb["steep"] < 0.015 and profile != "recommend":
        profile = "deep"
        k_final = max(k_final, 10)
        template_key = "deep"

    return {
        "profile": profile,
        "k": k_final,
        "use_memory": use_memory,
        "template_key": template_key
    }

# Doc Retrieval
def retrieve_docs_adaptive(q: str, k: int):
    kws = re.findall(r"[A-Za-z][A-Za-z\-]+", q)
    filt = {"heading_keywords": {"$in": [kw.lower() for kw in kws[:6]]}} if kws else None
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=DOCS_NS, filter=filt)
    hits = res.get("matches", [])
    if not hits:
        # fallback to unfiltered
        res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=DOCS_NS)
        hits = res.get("matches", [])
    return hits

# Memory Retrieval
def retrieve_memory(q: str, k: int = 3):
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=MEM_NS)
    return res.get("matches", [])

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

# Run Turn
history = []

def adaptive_rag_turn(user_text: str):
    knobs = choose_profile(user_text)
    doc_hits = retrieve_docs_adaptive(user_text, k=knobs["k"])
    mem_hits = retrieve_memory(user_text, k=3) if knobs["use_memory"] else None

    tpl = load_template(knobs["template_key"])
    prompt = tpl.format(
        history=format_history(history),
        query=user_text,
        context=format_context(doc_hits),
        memory_block=(format_memory(mem_hits) if mem_hits else "None")
    )

    resp = llm.generate_content(prompt)
    answer = getattr(resp, "text", "").strip()

    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": answer})

    print(f"[Adaptive profile: {knobs['profile']} | k={knobs['k']} | mem={bool(knobs['use_memory'])}]")
    print("Top docs:", [h["id"] for h in doc_hits[:3]])
    print(answer, "\n")
    return answer

if __name__ == "__main__":
    print("Adaptive RAG. Type 'exit' to quit.\n")
    while True:
        q = input("You: ").strip()
        if q.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not q:
            continue
        _ = adaptive_rag_turn(q)
```
