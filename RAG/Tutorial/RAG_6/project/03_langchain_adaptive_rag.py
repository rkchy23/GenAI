"""
Runnable Python script demonstrating Module 9: Self-Adaptive RAG in LangChain.
"""

import os
import re
import json
import time
from pathlib import Path
from dataclasses import dataclass
from textwrap import shorten

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Pinecone as LC_Pinecone
from langchain_core.documents import Document
from langchain.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from sentence_transformers import CrossEncoder

def get_key(filepath, env_name):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read().strip()
    return os.environ.get(env_name, "")

PINECONE_API_KEY = get_key("api_key.txt", "PINECONE_API_KEY")
GEMINI_API_KEY = get_key("gemini_api_key.txt", "GEMINI_API_KEY")

INDEX_NAME = "coffeeindex"
DOCS_NS = "docs"

# Inits
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")

if PINECONE_API_KEY:
    os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
    try:
        vstore_docs = LC_Pinecone.from_existing_index(index_name=INDEX_NAME, embedding=embedding, namespace=DOCS_NS)
    except Exception:
        vstore_docs = None
else:
    vstore_docs = None

if GEMINI_API_KEY:
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=GEMINI_API_KEY, transport="rest", temperature=0)
else:
    llm = None

# Initialize reranker
try:
    reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
except Exception:
    reranker = None

@dataclass
class Plan:
    k0: int
    top_m: int
    use_rerank: bool
    use_compress: bool
    budget_tokens: int
    per_doc_cap: int

def plan_query(q: str) -> Plan:
    ql = q.lower()
    broad = any(w in ql for w in ["compare", "guide", "how", "steps", "vs", "advantages", "disadvantages"])
    numeric = any(ch.isdigit() for ch in ql) or ":" in ql
    
    if broad:
        return Plan(k0=40, top_m=12, use_rerank=True, use_compress=True, budget_tokens=2200, per_doc_cap=280)
    if numeric:
        return Plan(k0=24, top_m=8,  use_rerank=True, use_compress=False, budget_tokens=1600, per_doc_cap=260)
    return Plan(k0=32, top_m=10, use_rerank=True, use_compress=True, budget_tokens=1800, per_doc_cap=260)

# Token estimation fallback
def est_tokens(txt: str) -> int: 
    return max(1, len(txt) // 4)

def trim_to_tokens(txt: str, max_tok: int) -> str: 
    return txt[:max_tok * 4]

# Reranking
def rerank(query: str, docs, top_m: int = 10):
    if not reranker:
        return docs[:top_m], [1.0] * len(docs[:top_m])
    pairs = [(query, d.page_content) for d in docs]
    scores = reranker.predict(pairs).tolist()
    order = sorted(range(len(docs)), key=lambda i: scores[i], reverse=True)[:top_m]
    return [docs[i] for i in order], [scores[i] for i in order]

# Pack docs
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
    '{{"confidence": float, "rationale": "reason"}}\n\n'
    'CONTEXT:\n{ctx}\n\nANSWER:\n{ans}'
)

def enforce_length(answer: str, max_sents=6):
    parts = re.split(r"(?<=[.!?])\s+", answer.strip())
    return " ".join(parts[:max_sents]) if parts else answer.strip()

# Run turn once
def answer_once(q: str, plan: Plan):
    # Retrieve candidates
    if vstore_docs:
        try:
            hits = vstore_docs.similarity_search_with_score(q, k=plan.k0)
            docs = [d for d, _ in hits]
        except Exception:
            docs = []
    else:
        docs = []

    # Mock documents fallback if vector database is empty
    if not docs:
        docs = [
            Document(page_content="Turmeric coffee blends espresso, steamed milk, and active organic turmeric root juice for digestion.", metadata={"doc_id": "turmeric_taste.html"}),
            Document(page_content="Saffron coffee uses warm milk, saffron threads, and espresso to provide a floral aroma and antioxidants.", metadata={"doc_id": "saffron_digestion.html"}),
            Document(page_content="Digestion benefits of turmeric come from curcumin, which stimulates bile production.", metadata={"doc_id": "curcumin.html"})
        ]

    # Reranking stage
    docs, _ = rerank(q, docs, top_m=plan.top_m)

    # Budget packing
    ctx_text, _ = pack_docs(docs, max_ctx_tokens=plan.budget_tokens, per_doc_cap=plan.per_doc_cap)
    
    # Generate Answer
    if llm:
        try:
            msg = (prompt_ans | llm).invoke({"q": q, "ctx": ctx_text})
            ans = enforce_length(getattr(msg, "content", msg), max_sents=6)
            
            # Verification & Confidence scoring
            issues = (verify_prompt | llm).invoke({"ctx": ctx_text, "ans": ans}).content.strip()
            conf_msg = (confidence_prompt | llm).invoke({"ctx": ctx_text, "ans": ans})
            
            try:
                # Remove markdown fences if model returned them
                raw_json = getattr(conf_msg, "content", conf_msg).strip()
                if raw_json.startswith("```"):
                    raw_json = re.sub(r"^```json\s*", "", raw_json)
                    raw_json = re.sub(r"\s*```$", "", raw_json)
                conf = json.loads(raw_json).get("confidence", 0.0)
            except Exception:
                conf = 0.5
        except Exception as e:
            ans = f"Error during generation: {e}"
            issues = "Error"
            conf = 0.0
    else:
        ans = "Gemini API Key is missing. Simulation Mode. Retrieved Context:\n" + ctx_text
        issues = "OK"
        conf = 1.0
        
    return ctx_text, ans, conf, issues

def adaptive_answer(q: str):
    plan = plan_query(q)
    print(f"Initial Plan selected: {plan}")
    ctx, ans, conf, issues = answer_once(q, plan)

    low_conf = conf < 0.5
    unknown = "I don't know" in ans
    if (low_conf or unknown) and llm:
        print("[ADAPTIVE RETRY] Low confidence or unknown answer. Relaxing retriever...")
        widened_plan = Plan(
            k0=plan.k0 + 24,
            top_m=min(plan.top_m + 4, plan.k0 + 24),
            use_rerank=True,
            use_compress=False,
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
    
    print("\n--- Adaptive Execution Results ---")
    print("PLAN:", plan)
    print("ANSWER:\n", answer)
    print("CONFIDENCE:", confidence)
    print("VERIFY:", issues)
