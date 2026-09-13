"""
Runnable Python script demonstrating Module 6: Runtime Adaptive RAG.
"""

import os
import re
import time
import yaml
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone
import google.generativeai as genai

# Load keys safely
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

TPLS = {
    "lite":      "prompts/adaptive_lite.yaml",
    "standard":  "prompts/adaptive_standard.yaml",
    "deep":      "prompts/adaptive_deep.yaml",
    "recommend": "prompts/adaptive_recommend.yaml",
}

def load_template(key: str) -> str:
    path = TPLS[key]
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)["template"]
    return "Use CONTEXT to answer QUESTION: {query}. Context: {context}"

# Lexical analyzer
def lexical_signals(q: str) -> dict:
    ql = q.lower()
    return {
        "is_compare": bool(re.search(r"\bvs\b|compare|difference between", ql)),
        "is_recommend": bool(re.search(r"\bsuggest|recommend|for me|i prefer|what should i try", ql)),
        "has_units": bool(re.search(r"\b\d+ ?(mg|ml|g|%|minutes|min|ratio|:|°c|celsius)\b", ql)),
        "is_why_how": bool(re.search(r"\bwhy|how\b", ql)),
        "len_tokens": len(re.findall(r"[A-Za-z0-9\-]+", ql)),
    }

# Confidence analyzer (Retrieval Steepness)
def probe_retrieval(q: str, top_k: int = 12):
    if not index:
        return {"hits": [], "scores": [], "steep": 0.0, "mean": 0.0}
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    try:
        res = index.query(vector=qv, top_k=top_k, include_values=False, include_metadata=True, namespace=DOCS_NS)
        hits = res.get("matches", [])
    except Exception:
        hits = []
    
    scores = [h["score"] for h in hits] if hits else []
    if not scores: 
        return {"hits": [], "scores": [], "steep": 0.0, "mean": 0.0}
        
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

    if sig["has_units"] or (sig["len_tokens"] < 6 and prb["steep"] > 0.05):
        profile = "lite"
        k_final = 4
        template_key = "lite"
    elif sig["is_compare"] or sig["is_why_how"]:
        profile = "deep"
        k_final = 10
        template_key = "deep"

    if sig["is_recommend"]:
        profile = "recommend"
        k_final = 6
        use_memory = True
        template_key = "recommend"

    if prb["steep"] < 0.015 and profile != "recommend":
        profile = "deep"
        k_final = max(k_final, 10)
        template_key = "deep"

    return {
        "profile": profile,
        "k": k_final,
        "use_memory": use_memory,
        "template_key": template_key,
        "steepness": prb["steep"]
    }

def retrieve_docs_adaptive(q: str, k: int):
    if not index:
        return []
    kws = re.findall(r"[A-Za-z][A-Za-z\-]+", q)
    filt = {"heading_keywords": {"$in": [kw.lower() for kw in kws[:6]]}} if kws else None
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    try:
        res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=DOCS_NS, filter=filt)
        hits = res.get("matches", [])
        if not hits:
            res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=DOCS_NS)
            hits = res.get("matches", [])
        return hits
    except Exception:
        return []

def retrieve_memory(q: str, k: int = 3):
    if not index:
        return []
    qv = embedder.encode([q], normalize_embeddings=True)[0].tolist()
    try:
        res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=MEM_NS)
        return res.get("matches", [])
    except Exception:
        return []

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

    print(f"[Adaptive profile: {knobs['profile']} | k={knobs['k']} | mem={bool(knobs['use_memory'])} | steepness={knobs['steepness']:.4f}]")
    print("---- ANSWER ----")
    print(answer, "\n")
    return answer

if __name__ == "__main__":
    print("Adaptive RAG. Type 'exit' to quit.\n")
    while True:
        try:
            q = input("You: ").strip()
            if q.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break
            if not q:
                continue
            adaptive_rag_turn(q)
        except (KeyboardInterrupt, EOFError):
            break
