"""
Runnable Python script demonstrating Module 4: Memory-Based RAG.
"""

import os
import re
import time
import yaml
from pathlib import Path
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone, ServerlessSpec
import google.generativeai as genai

# Setup helper for keys
def get_key(filepath, env_name):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read().strip()
    return os.environ.get(env_name, "")

PINECONE_API_KEY = get_key("api_key.txt", "PINECONE_API_KEY")
GEMINI_API_KEY = get_key("gemini_api_key.txt", "GEMINI_API_KEY")

if not PINECONE_API_KEY or not GEMINI_API_KEY:
    print("[WARNING] Please check that 'api_key.txt' and 'gemini_api_key.txt' contain valid keys.")

# Initialize services
embedder = SentenceTransformer("paraphrase-MiniLM-L6-v2")
pc = Pinecone(api_key=PINECONE_API_KEY or "DUMMY_KEY")
INDEX_NAME = "coffeeindex"

try:
    index = pc.Index(INDEX_NAME)
except Exception:
    index = None

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
llm = genai.GenerativeModel("gemini-1.5-flash")

DOCS_NS = "docs"
USER_ID = "user_001"
MEM_NS = f"mem_{USER_ID}"

# Load prompt template from YAML
def load_prompt_template(path: str) -> str:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return data["template"]
    return """
    You are a coffee expert. Use CONTEXT and RELEVANT_MEMORY to answer the QUESTION.
    Conversation so far: {history}
    Memory: {memory_block}
    QUESTION: {query}
    CONTEXT: {context_block}
    """

PROMPT_TEMPLATE = load_prompt_template("prompts/coffee_memory_rag.yaml")

# Memory logic
def extract_user_facts(user_text: str):
    pats = [
        r"\bI (?:like|love|prefer)\b[^.]+",
        r"\bI (?:avoid|usually|often|am)\b[^.]+",
        r"\bMy [A-Za-z ]+\b[^.]+"
    ]
    findings = []
    for pat in pats:
        findings += [m.group(0).strip() for m in re.finditer(pat, user_text, flags=re.I)]
    return sorted(set(findings))

def add_memory_facts(facts):
    if not facts or not index:
        return
    vecs = embedder.encode(facts, normalize_embeddings=True).tolist()
    now = int(time.time())
    payload = []
    for i, fact in enumerate(facts):
        vid = f"{USER_ID}:{now}:{i}"
        meta = {"fact": fact, "user_id": USER_ID, "ts": now}
        payload.append((vid, vecs[i], meta))
    try:
        index.upsert(vectors=payload, namespace=MEM_NS)
    except Exception as e:
        print(f"[ERROR] Failed to save memory facts: {e}")

def retrieve_memory(query_text: str, k: int = 3):
    if not index:
        return []
    qv = embedder.encode([query_text], normalize_embeddings=True)[0].tolist()
    try:
        res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=MEM_NS)
        return res.get("matches", [])
    except Exception:
        return []

def retrieve_docs(query_text: str, k: int = 5):
    if not index:
        return []
    qv = embedder.encode([query_text], normalize_embeddings=True)[0].tolist()
    try:
        res = index.query(vector=qv, top_k=k, include_values=False, include_metadata=True, namespace=DOCS_NS)
        return res.get("matches", [])
    except Exception:
        return []

# Formatting
def format_history(history):
    if not history: 
        return "None"
    return "\n".join(f"{'User' if t['role']=='user' else 'Assistant'}: {t['content']}" for t in history)

def format_memory(mem_hits):
    if not mem_hits: 
        return "None"
    return "\n".join(f"- {h['metadata'].get('fact','')}" for h in mem_hits)

def format_context(doc_hits):
    if not doc_hits: 
        return "None"
    return "\n".join(f"[{h.get('id', '')}] {h.get('metadata', {}).get('title', 'Untitled')}" for h in doc_hits)

# RAG Turn
history = []

def rag_turn(user_text: str) -> str:
    # Extract & Store facts
    new_facts = extract_user_facts(user_text)
    if new_facts:
        print(f"[Memory Extracted]: {new_facts}")
        add_memory_facts(new_facts)

    # Retrieval
    doc_hits = retrieve_docs(user_text, k=5)
    mem_hits = retrieve_memory(user_text, k=3)

    # Assemble Prompt
    prompt = PROMPT_TEMPLATE.format(
        history=format_history(history),
        memory_block=format_memory(mem_hits),
        query=user_text,
        context_block=format_context(doc_hits)
    )

    # LLM Call
    if GEMINI_API_KEY:
        try:
            resp = llm.generate_content(prompt)
            answer = getattr(resp, "text", "").strip()
        except Exception as e:
            answer = f"Gemini Error: {e}"
    else:
        answer = "Gemini Key Missing (Static Demo Mode)"

    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": answer})

    print("---- DOCS RETRIEVED ----")
    if doc_hits:
        for h in doc_hits:
            print(f"ID: {h['id']} | Score: {h['score']:.3f}")
    else:
        print("(None or Vector Database offline)")
    
    print("---- MEMORY RETRIEVED ----")
    if mem_hits:
        for h in mem_hits:
            print(f"- {h['metadata']['fact']}")
    else:
        print("(None/Offline)")
        
    print("---- ANSWER ----")
    print(answer, "\n")
    return answer

if __name__ == "__main__":
    print("Coffee Memory-RAG system. Type 'exit' to quit.\n")
    while True:
        try:
            q = input("You: ").strip()
            if q.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break
            if not q:
                continue
            rag_turn(q)
        except (KeyboardInterrupt, EOFError):
            break
