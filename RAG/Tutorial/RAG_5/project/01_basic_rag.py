"""
Runnable Python script demonstrating Module 1 & 2: Basic RAG Pipeline.
"""

import os
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

# Load API keys safely
def get_key(filepath, env_name):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read().strip()
    return os.environ.get(env_name, "")

PINECONE_API_KEY = get_key("api_key.txt", "PINECONE_API_KEY")
GEMINI_API_KEY = get_key("gemini_api_key.txt", "GEMINI_API_KEY")

if not PINECONE_API_KEY or not GEMINI_API_KEY:
    print("[WARNING] Please verify that 'api_key.txt' and 'gemini_api_key.txt' exist and contain your API keys.")

# 1. Setup Clients
model = SentenceTransformer("paraphrase-MiniLM-L6-v2")

pc = Pinecone(api_key=PINECONE_API_KEY or "DUMMY_KEY")
index = pc.Index("coffeeindex")

import google.generativeai as genai
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
model_gemini = genai.GenerativeModel("gemini-1.5-flash")

# 2. Define Query
query = "AI in simulations"
query_embedding = model.encode(query).tolist()

print(f"Querying Pinecone for: '{query}'...")
try:
    search_results = index.query(
        vector=query_embedding,
        top_k=5,
        include_values=False,
        include_metadata=True
    )
    matches = search_results.get("matches", [])
except Exception as e:
    print(f"[ERROR] Pinecone search failed: {e}")
    print("Fallback: using mock data for demonstration.")
    matches = [
        {"id": "doc1", "score": 0.89, "metadata": {"headings": "AI in coffee simulations | Digital Twin brewing"}},
        {"id": "doc2", "score": 0.74, "metadata": {"headings": "Simulation modeling in beverages"}}
    ]

contexts = []
for match in matches:
    print(f"ID: {match['id']} | Score: {match['score']:.4f}")
    print(f"Metadata: {match['metadata']}")
    print("---")
    contexts.append(match['metadata'].get("headings", ""))

# 3. Prompt construction
def build_prompt(query, contexts):
    joined_context = "\n\n".join(contexts)
    return f"""
You are a helpful assistant. Use the following CONTEXT to answer the QUESTION.
If the answer is not in the context, say "I don't know from the provided documents."

CONTEXT:
{joined_context}

QUESTION: {query}
"""

prompt = build_prompt(query, contexts)

print("\n--- Built Prompt ---")
print(prompt)

print("\nCalling Gemini LLM...")
if GEMINI_API_KEY:
    try:
        response = model_gemini.generate_content(prompt)
        print("\nAnswer:\n", response.text)
    except Exception as e:
        print(f"[ERROR] Gemini generation failed: {e}")
else:
    print("[INFO] Gemini API Key is missing. Skipping LLM call.")
