# Module 9: Self-Adaptive RAG in LangChain

In this module, we implement a Self-Adaptive RAG system. Rather than running a static pipeline, the system uses a planner to dynamically adjust retrieval parameters, re-ranks and compresses candidates, evaluates response confidence, and triggers a retry loop with relaxed parameters if confidence is low.

---

## 1. Self-Adaptive RAG Pipeline Architecture

Below is the execution architecture of the Self-Adaptive RAG system:

```mermaid
graph TD
    UserQuery["User Query"] --> Planner["1. Planner Module<br>(Classify query scope)"]
    
    %% Planner Decisions
    Planner -->|Compare/Broad| BroadPlan["Set Plan: k0=40, top_m=12, compress=True"]
    Planner -->|Numeric/Factual| NumPlan["Set Plan: k0=24, top_m=8, compress=False"]
    Planner -->|Standard| StdPlan["Set Plan: k0=32, top_m=10, compress=True"]

    %% Retrieval & Prep
    BroadPlan & NumPlan & StdPlan --> Retrieval["2. Candidate Retrieval Module<br>(Wide initial dense query)"]
    Retrieval --> Rerank["3. Reranker Module<br>(Cross-Encoder ms-marco)"]
    Rerank --> LLM_Compress["4. Compressor Module<br>(LLMChainExtractor)"]
    LLM_Compress --> BudgetPack["5. Budget Packing Module<br>(tiktoken count & trim)"]
    
    %% Generation
    BudgetPack --> LLM_Answer["6. LLM Generator Module<br>(Gemini-1.5-Flash)"]
    LLM_Answer --> Verifier{"7. Verifier & Confidence Module<br>(Check grounding & rate confidence)"}
    
    %% Loop check
    Verifier -->|Confidence >= 0.5 & Grounded| Deliver["8. Deliver Response to User"]
    Verifier -->|Confidence < 0.5 OR Unknown| Retry{"9. Trigger Retry Policy"}
    
    Retry -->|Relax parameters: k0+24, no compression| Retrieval
```

---

## 2. Implementation Code (adaptive_rag.py)

Below is the complete implementation of the Self-Adaptive planner and retry executor:

```python
import os
import math
import json
import time
import re
from pathlib import Path
from dataclasses import dataclass
from textwrap import shorten

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Pinecone as LC_Pinecone
from langchain_core.documents import Document
from langchain.prompts import ChatPromptTemplate, PromptTemplate
from sentence_transformers import CrossEncoder
from langchain.retrievers.document_compressors import LLMChainExtractor

# 1. Config & Setup
INDEX_NAME = "coffeeindex"
DOCS_NS = "docs"

PINECONE_API_KEY = Path("api_key.txt").read_text(encoding="utf-8").strip()
GEMINI_KEY = Path("gemini_key.txt").read_text(encoding="utf-8").strip()

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=GEMINI_KEY, transport="rest", temperature=0)
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")
vstore_docs = LC_Pinecone.from_existing_index(index_name=INDEX_NAME, embedding=embedding, namespace=DOCS_NS)

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
extractor = LLMChainExtractor.from_llm(llm)

@dataclass
class Plan:
    k0: int                # initial top-k for dense retrieval
    top_m: int             # how many to keep after rerank/compress
    use_rerank: bool
    use_compress: bool
    budget_tokens: int     # total context budget (tokens)
    per_doc_cap: int       # cap per doc (tokens)

# 2. Heuristic Query Planner
def plan_query(q: str) -> Plan:
    ql = q.lower()
    broad = any(w in ql for w in ["compare", "guide", "how", "steps", "vs", "advantages", "disadvantages"])
    numeric = any(ch.isdigit() for ch in ql) or ":" in ql
    
    if broad:
        return Plan(k0=40, top_m=12, use_rerank=True, use_compress=True, budget_tokens=2200, per_doc_cap=280)
    if numeric:
        return Plan(k0=24, top_m=8,  use_rerank=True, use_compress=False, budget_tokens=1600, per_doc_cap=260)
    return Plan(k0=32, top_m=10, use_rerank=True, use_compress=True, budget_tokens=1800, per_doc_cap=260)

# Helper formatting & token utilities
def to_context_block(docs, max_chars=420):
    if not docs: return "(no context)"
    lines = []
    for d in docs:
        md = d.metadata or {}
        did = md.get("doc_id") or f"{md.get('file_name','src')}#{md.get('chunk_id','?')}"
        clean = (d.page_content or "").replace("\n"," ")
        lines.append(f"[{did}] {shorten(clean, max_chars, placeholder=' ...')}")
    return "\n".join(lines)

def est_tokens(txt: str) -> int: 
    return max(1, len(txt) // 4)

def trim_to_tokens(txt: str, max_tok: int) -> str: 
    return txt[:max_tok * 4]

# Reranking and Packing
def rerank(query: str, docs, top_m: int = 10):
    pairs = [(query, d.page_content) for d in docs]
    scores = reranker.predict(pairs).tolist()
    order = sorted(range(len(docs)), key=lambda i: scores[i], reverse=True)[:top_m]
    return [docs[i] for i in order], [scores[i] for i in order]

def compress_docs(query: str, docs):
    return extractor.compress_documents(docs, query=query)

def pack_docs(docs, max_ctx_tokens=1800, per_doc_cap=280, sep="\n\n---\n\n"):
    budget = max_ctx_tokens
    out_parts, used = [], 0
    for d in docs:
        txt = d.page_content or ""
        txt = trim_to_tokens(txt, per_doc_cap)
        need = est_tokens(txt) + (est_tokens(sep) if out_parts else 0)
        if used + need > budget:
            remain = budget - used - (est_tokens(sep) if out_parts else 0)
            if remain <= 0: break
            txt = trim_to_tokens(txt, remain)
            if not txt: break
        if out_parts: out_parts.append(sep)
        out_parts.append(txt)
        used += est_tokens(txt) + (est_tokens(sep) if len(out_parts) > 1 else 0)
    return "".join(out_parts), used

# Prompts
prompt_ans = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful coffee expert. Use ONLY CONTEXT to answer.\n"
               "If not in CONTEXT, say: I don't know from the provided documents.\n"
               "Cite sources by [DocID]. Keep answers under 6 sentences."),
    ("human", "QUESTION:\n{q}\n\nCONTEXT:\n{ctx}")
])

verify_prompt = PromptTemplate.from_template(
    "Given CONTEXT and ANSWER, list factual errors or missing citations. Return 'OK' if none.\n\n"
    "CONTEXT:\n{ctx}\n\nANSWER:\n{ans}"
)

confidence_prompt = PromptTemplate.from_template(
    'Rate confidence 0.0-1.0 based ONLY on CONTEXT. Return JSON: '
    '{"confidence": float, "rationale": "reason"}\n\n'
    'CONTEXT:\n{ctx}\n\nANSWER:\n{ans}'
)

def enforce_length(answer: str, max_sents=6):
    parts = re.split(r"(?<=[.!?])\s+", answer.strip())
    return " ".join(parts[:max_sents]) if parts else answer.strip()

# 3. Execution Turn with Retry Logic
def answer_once(q: str, plan: Plan):
    hits = vstore_docs.similarity_search_with_score(q, k=plan.k0)
    docs = [d for d, _ in hits]
    if not docs: return "(no context)", "(no answer)", 0.0, "no docs"

    if plan.use_rerank:
        docs, _ = rerank(q, docs, top_m=plan.top_m)
    else:
        docs = docs[:plan.top_m]

    if plan.use_compress:
        docs = compress_docs(q, docs)

    ctx_text, _ = pack_docs(docs, max_ctx_tokens=plan.budget_tokens, per_doc_cap=plan.per_doc_cap)
    
    # Generate Answer
    msg = (prompt_ans | llm).invoke({"q": q, "ctx": ctx_text})
    ans = enforce_length(getattr(msg, "content", msg), max_sents=6)

    # Verify and Confidence Check
    issues = (verify_prompt | llm).invoke({"ctx": ctx_text, "ans": ans}).content.strip()
    conf_msg = (confidence_prompt | llm).invoke({"ctx": ctx_text, "ans": ans})
    try:
        conf = json.loads(getattr(conf_msg, "content", conf_msg)).get("confidence", 0.0)
    except Exception:
        conf = 0.0
        
    return ctx_text, ans, conf, issues

def adaptive_answer(q: str):
    plan = plan_query(q)
    ctx, ans, conf, issues = answer_once(q, plan)

    # Trigger Retry Loop if confidence is low or LLM refused
    low_conf = conf < 0.5
    unknown = "I don't know" in ans
    if low_conf or unknown:
        print("[ADAPTIVE RETRY] Low confidence or unknown response. Relaxing retrieval...")
        widened_plan = Plan(
            k0=plan.k0 + 24,
            top_m=min(plan.top_m + 4, plan.k0 + 24),
            use_rerank=True,
            use_compress=False,  # Turn off compression to keep more context
            budget_tokens=plan.budget_tokens + 600,
            per_doc_cap=plan.per_doc_cap
        )
        ctx2, ans2, conf2, issues2 = answer_once(q, widened_plan)
        if conf2 >= conf:
            return widened_plan, ctx2, ans2, conf2, issues2
            
    return plan, ctx, ans, conf, issues

if __name__ == "__main__":
    query_str = "Compare turmeric vs saffron coffee for taste and digestion, with non-dairy ideas."
    plan, ctx_used, answer, confidence, issues = adaptive_answer(query_str)
    
    print("\n--- Execution Details ---")
    print("PLAN USED:", plan)
    print("ANSWER:\n", answer)
    print("CONFIDENCE:", confidence)
    print("VERIFY ISSUES:", issues)
```
