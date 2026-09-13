"""
Runnable Python script demonstrating Module 5: Intent-Based Branched RAG.
"""

import os
import re
import time
import yaml
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone
import google.generativeai as genai

# Setup helper for keys
def get_key(filepath, env_name):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read().strip()
    return os.environ.get(env_name, "")

PINECONE_API_KEY = get_key("api_key.txt", "PINECONE_API_KEY")
GEMINI_API_KEY = get_key("gemini_api_key.txt", "GEMINI_API_KEY")

pc = Pinecone(api_key=PINECONE_API_KEY or "DUMMY_KEY")
try:
    index = pc.Index("coffeeindex")
except Exception:
    index = None

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
llm = genai.GenerativeModel("gemini-1.5-flash")

DOCS_NS = "docs"
MEM_NS = "mem_user_001"
embedder = SentenceTransformer("paraphrase-MiniLM-L6-v2")

# 1. Router
def route_query(q: str) -> str:
    ql = q.lower()
    if re.search(r"\bvs\b|compare|difference between", ql):
        return "compare"
    if re.search(r"\bsuggest|recommend|for me|i prefer|what should i try", ql):
        return "recommend"
    if re.search(r"\b\d+ ?(mg|ml|g|%|minutes|min|ratio|:|°c|celsius)\b", ql):
        return "lookup"
    return "explain"

# 2. Specialized Retrieval
def embed(text: str):
    return embedder.encode([text], normalize_embeddings=True)[0].tolist()

def retrieve_docs(query_text: str, k: int = 5, keywords=None):
    if not index:
        return []
    vec = embed(query_text)
    filt = {"heading_keywords": {"$in": [kw.lower() for kw in keywords]}} if keywords else None
    try:
        res = index.query(vector=vec, top_k=k, include_values=False, include_metadata=True, namespace=DOCS_NS, filter=filt)
        return res.get("matches", [])
    except Exception:
        return []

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

def retrieve_memory(q: str, k: int = 3):
    if not index:
        return []
    vec = embed(q)
    try:
        res = index.query(vector=vec, top_k=k, include_values=False, include_metadata=True, namespace=MEM_NS)
        return res.get("matches", [])
    except Exception:
        return []

# 3. Load templates
TEMPLATE_PATHS = {
    "explain":   "prompts/branch_explain.yaml",
    "compare":   "prompts/branch_compare.yaml",
    "recommend": "prompts/branch_recommend.yaml",
    "lookup":    "prompts/branch_lookup.yaml",
}

def load_template(branch: str) -> str:
    path = TEMPLATE_PATHS[branch]
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)["template"]
    return "Use context to answer. QUESTION: {query}. CONTEXT: {context_block}"

# Formatting
def format_history(history):
    if not history: return "None"
    return "\n".join(f"{'User' if h['role']=='user' else 'Assistant'}: {h['content']}" for h in history)

def format_context(hits):
    if not hits: return "None"
    return "\n".join(f"[{h.get('id','')}] {h.get('metadata',{}).get('title','Untitled')}" for h in hits)

def format_memory(mem_hits):
    if not mem_hits: return "None"
    return "\n".join(f"- {h['metadata'].get('fact','')}" for h in mem_hits)

# Run Turn
history = []

def branched_rag_turn(user_text: str):
    branch = route_query(user_text)
    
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

    if GEMINI_API_KEY:
        try:
            resp = llm.generate_content(prompt)
            answer = getattr(resp, "text", "").strip()
        except Exception as e:
            answer = f"Gemini Error: {e}"
    else:
        answer = "Gemini Key Missing (Static Demo)"

    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": answer})

    print(f"[Routed Branch: {branch}] | Retrieved: {len(doc_hits)} docs")
    print("---- ANSWER ----")
    print(answer, "\n")
    return answer

if __name__ == "__main__":
    print("Branched RAG. Type 'exit' to quit.\n")
    while True:
        try:
            q = input("You: ").strip()
            if q.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break
            if not q:
                continue
            branched_rag_turn(q)
        except (KeyboardInterrupt, EOFError):
            break
