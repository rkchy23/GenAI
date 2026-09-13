# Module 2: Prompt Templating for RAG Pipelines

In this module, we will learn about prompt templates, why they are important for reliability and maintainability, and how to separate prompt design from code logic using external YAML files.

---

## 1. Prompt Injection and Processing Flow

Here is how a prompt template acts as a bridge between retrieval results, user queries, and the LLM:

```mermaid
graph LR
    %% Data Inputs
    Query["User Query"] --> Format["Template Formatter"]
    Context["Retrieved Context Docs"] --> Format
    YAML["YAML Prompt File<br>(prompts/coffee_rag_template.yaml)"] -->|Load template| Format
    
    %% Output
    Format -->|Compile Prompt| Prompt["Structured Prompt<br>(Rules + Context + Query)"]
    Prompt --> LLM["LLM (Gemini)"]
    LLM --> Answer["Consistent Answer"]

    %% Styles
    style YAML fill:#fcf,stroke:#333,stroke-width:1px
    style Format fill:#ddf,stroke:#333,stroke-width:1px
    style LLM fill:#dfd,stroke:#333,stroke-width:2px
```

---

## 2. Introduction to Prompt Templates

### 2.1 What Prompt Templates Do
Prompt templates define a reusable structure for instructions given to the LLM. Instead of writing a new free-form prompt for every query, the template acts as a fixed frame with placeholders such as `{query}` and `{context}` that get filled dynamically at runtime.

### 2.2 Why They Are Important
Prompt templates bring consistency to outputs, reduce hallucinations, and make RAG systems easier to maintain. They allow engineers to manage prompts as a formal component of the pipeline, version them, and update them without changing the business logic.

### 2.3 Industry Use
In production, templates are treated like source code. They are version-controlled, reviewed, and tested on evaluation datasets. Large organizations often maintain a prompt library or registry, tagging templates by use case, owner, and version.

---

## 3. Implementation Example

We now build a simple question answering system on top of our Pinecone index containing coffee-related webpages.

### 3.1 Retrieval from Pinecone

```python
import os
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

model = SentenceTransformer("paraphrase-MiniLM-L6-v2")
pc = Pinecone(api_key=os.environ.get("PINECONE_API_KEY"))
index = pc.Index("coffeeindex")

query = "What is Ashwagandha coffee?"
query_embedding = model.encode(query).tolist()

search_results = index.query(
    vector=query_embedding,
    top_k=5,
    include_values=False,
    include_metadata=True
)

contexts = []
for match in search_results["matches"]:
    contexts.append(match['metadata'].get("headings", ""))
```

### 3.2 Template File in YAML

Create a file at `prompts/coffee_rag_template.yaml`:

```yaml
name: coffee_rag_template
description: Template for answering coffee related questions
template: |
  You are a coffee expert assistant. Use the following CONTEXT to answer the QUESTION.
  If the answer is not found, reply: "I don't know from the provided documents."

  QUESTION: {query}

  CONTEXT:
  {context}
```

### 3.3 Python to Load and Use Template

```python
import yaml
import google.generativeai as genai

# Load YAML template
with open("prompts/coffee_rag_template.yaml", "r") as f:
    data = yaml.safe_load(f)
template = data["template"]

# Build prompt by filling placeholders
prompt = template.format(query=query, context="\n\n".join(contexts))

# Call Gemini
with open("gemini_api_key.txt", "r") as f:
    gemini_key = f.read().strip()
genai.configure(api_key=gemini_key)
model_gemini = genai.GenerativeModel("gemini-1.5-flash")

response = model_gemini.generate_content(prompt)
print("Answer:\n", response.text)
```

---

## 4. Key Takeaway

Prompt templates transform retrieval results into structured inputs for the LLM. They enforce consistency, allow maintainability through external storage and version control, and make RAG pipelines production-ready. This sets the foundation for more advanced strategies like memory-based RAG and corrective RAG.
