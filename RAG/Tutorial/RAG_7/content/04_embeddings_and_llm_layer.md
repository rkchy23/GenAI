# Module 4: Embeddings & LLM Layer

In this module, we explore the **Embeddings and LLM Layer**—the dual-engine of LlamaIndex that combines numerical vector translation with generative storytelling.

---

## 1. The Translator & Storyteller Paradigm

In LlamaIndex, retrieval and generation are divided into two complementary roles:

```mermaid
graph LR
    subgraph Translator Stage [Embedding Model = The Translator]
        RawText[Human Text / Query] -->|Vector Encoding| DenseVec["Vector GPS Coordinates<br>(e.g. 768-d Floating Points)"]
    end

    subgraph Storyteller Stage [LLM Generator = The Storyteller]
        Context[Retrieved Node Context] & UserQ[User Query] -->|Prompt Assembly| Prompt[Structured Prompt]
        Prompt -->|LLM Synthesis| Answer[Fluent & Grounded Response]
    end

    DenseVec -->|Nearest Neighbor Search| Context
```

* **The Embedding Model (Translator)**: Converts unstructured text into numerical vector embeddings (GPS coordinates). Vectors representing semantically similar concepts (e.g., "Turmeric Coffee" and "Golden Latte") sit close together in vector space.
* **The LLM (Storyteller)**: Reads the raw text associated with the retrieved vectors, evaluates context validity, and generates natural-language answers, summaries, or JSON outputs.

---

## 2. Configuration via the `Settings` Object

LlamaIndex centralizes model configuration using the global `Settings` object, eliminating the need to pass model instances through every single function.

```python
import os
from llama_index.core import Settings
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.llms.google_genai import GoogleGenAI

# Prevent unintended fallback calls to third-party services
os.environ.pop("OPENAI_API_KEY", None)

# Configure global Embedding Translator
Settings.embed_model = GoogleGenAIEmbedding(
    model_name="models/text-embedding-004",  # 768-dimensional vector space
    api_key=os.environ.get("GOOGLE_API_KEY") or os.environ["GEMINI_API_KEY"]
)

# Configure global LLM Storyteller
Settings.llm = GoogleGenAI(
    model="gemini-1.5-flash",
    temperature=0.2,
    max_tokens=512,
    api_key=os.environ.get("GOOGLE_API_KEY") or os.environ["GEMINI_API_KEY"]
)
```

---

## 3. Critical Model Alignment Rules

### 1. Vector Dimension Match
The vector dimension of the embedding model **must strictly match** the index schema in your vector database:
* **Google Gemini `text-embedding-004`**: 768 dimensions.
* **OpenAI `text-embedding-3-small`**: 1,536 dimensions.
* **HuggingFace `all-MiniLM-L6-v2`**: 384 dimensions.

> [!CAUTION]
> If you index documents using `text-embedding-004` (768-d) into Pinecone, you **must** use `text-embedding-004` when querying. Querying with a different model will result in dimension mismatch errors or garbage retrieval.

### 2. Disabling LLMs for Retrieval-Only Pipelines
When executing indexing tasks, vector upserts, or pure node inspection, you can hard-disable LLM generation to prevent accidental API consumption:

```python
from llama_index.core import Settings

# Hard disable LLM generation
Settings.llm = None
```

---

## 4. Supported Embedding & LLM Providers

LlamaIndex provides plug-and-play integrations with leading cloud providers and local models:

| Provider Category | Embedding Options | LLM Options | Use Case |
| :--- | :--- | :--- | :--- |
| **Google GenAI** | `models/text-embedding-004` | `gemini-1.5-flash`, `gemini-1.5-pro` | Cost-effective, large context windows, fast. |
| **OpenAI** | `text-embedding-3-small/large` | `gpt-4o`, `gpt-4-turbo` | General purpose production gold standard. |
| **HuggingFace / Local** | `all-MiniLM-L6-v2`, `bge-small-en` | Ollama (`llama3`, `mistral`), llama.cpp | Data privacy, offline air-gapped environments. |
| **Cohere** | `embed-english-v3` | Command R+ | Multilingual enterprise search. |
