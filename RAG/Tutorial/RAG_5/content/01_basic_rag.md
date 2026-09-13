# Module 1: Building a Basic RAG Pipeline

In this module, we will explore the transition from storing embedded documents in a vector store to query answering, identify the core components of a Retrieval-Augmented Generation (RAG) pipeline, and walk through a python implementation using Pinecone and Gemini.

---

## 1. Pipeline Architecture (Module-Wise Block Diagram)

Below is the module-wise architecture of a basic RAG pipeline:

```mermaid
graph TD
    %% User input flow
    UserQuery["User Query (Text)"] -->|Input| Embedder["1. Embedding Module<br>(sentence-transformers)"]
    
    %% Vector database query flow
    Embedder -->|Query Vector| Pinecone["2. Vector DB Retrieval Module<br>(Pinecone Vector Index)"]
    Pinecone -->|Retrieve Top-k Context Docs| PromptBuilder["3. Prompt Construction Module<br>(Context + Template)"]
    
    %% Prompt completion flow
    UserQuery -->|Insert Query| PromptBuilder
    PromptBuilder -->|Formatted Prompt| GeminiLLM["4. LLM Generation Module<br>(Gemini-1.5-Flash)"]
    GeminiLLM -->|Generate Response| FinalAnswer["Answer Response"]

    %% Styling
    style UserQuery fill:#f9f,stroke:#333,stroke-width:2px
    style Pinecone fill:#bbf,stroke:#333,stroke-width:2px
    style GeminiLLM fill:#bfb,stroke:#333,stroke-width:2px
    style FinalAnswer fill:#fbb,stroke:#333,stroke-width:2px
```

---

## 2. From Index to Question Answering

Once documents are embedded and stored in Pinecone, the next step is to make the index useful. Retrieval by itself only returns fragments of documents. What we really want is a system that can take those fragments and generate coherent answers. A RAG pipeline does exactly this: it retrieves relevant pieces of text and passes them to a Large Language Model (LLM), which then produces a grounded response.

---

## 3. Components of the Pipeline

### 3.1 Query Embedding and Retrieval
A user’s query is encoded into a vector using the same embedding model as the documents. The vector database is then searched to find the most similar entries. These entries often carry metadata (headings, keywords, timestamps) which helps filter and refine results.

### 3.2 Prompt Construction
The retrieved context needs to be passed to the LLM in a clear, structured way. A simple prompt template asks the LLM to answer strictly from the provided context and admit when no answer is available. This ensures answers are reliable and not hallucinated.

### 3.3 LLM Generation
Finally, the LLM (Gemini in our case) receives the query and the retrieved context and produces a natural-language response. The generation step converts raw retrieval results into an answer that users can directly understand.

---

## 4. Implementation Walkthrough

Here is the implementation walkthrough for a basic RAG flow.

### 4.1 Retrieval from Pinecone

```python
import os
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

# Initialize embedding model and Pinecone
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
    print(f"ID: {match['id']} | Score: {match['score']:.4f}")
    print(f"Metadata: {match['metadata']}")
    print("---")
    contexts.append(match['metadata'].get("headings", ""))
```

### 4.2 Prompt Template

```python
def build_prompt(query, contexts):
    joined_context = "\n\n".join(contexts)
    return f"""
You are a helpful assistant. Use the following CONTEXT to answer the QUESTION.
If the answer is not in the context, say "I don't know from the provided documents."

CONTEXT:
{joined_context}

QUESTION: {query}
"""
```

### 4.3 Calling Gemini

```python
import google.generativeai as genai

# Setup API Key
with open('gemini_api_key.txt', 'r') as f:
    gemini_key = f.read().strip()
genai.configure(api_key=gemini_key)

model_gemini = genai.GenerativeModel("gemini-1.5-flash")

prompt = build_prompt(query, contexts)
response = model_gemini.generate_content(prompt)

print("Answer:\n", response.text)
```

---

## 5. Key Takeaway

A basic RAG pipeline ties together retrieval and generation. The retriever ensures the LLM has access to relevant information, and the LLM transforms this raw context into coherent answers. This pipeline is the foundation upon which more advanced features like memory, reranking, and adaptive retrieval are built.
