# Module 4: Query Transformations in LangChain

In this module, we explore query transformation patterns. By reshaping the user's natural language input before querying the database, we can significantly improve retrieval recall and precision.

---

## 1. Query Transformation Flowchart

Below is a flowchart demonstrating how different query transformation modules process user inputs:

```mermaid
graph TD
    UserQuery["User Input Query"] --> Router{"Transformation Router"}
    
    %% Routes
    Router -->|Paraphrasing / Expansion| MultiQuery["1. Multi-Query Expansion Module<br>(Generate 3-4 semantic variants)"]
    Router -->|Attribute Filtering| SelfQuery["2. Self-Query Module<br>(Extract semantic filters & content query)"]
    Router -->|Comparison / Multi-part| Decomp["3. Sub-Question Decomposition Module<br>(Decompose into independent tasks)"]
    Router -->|Non-English Input| Translate["4. Translation Module<br>(Translate to corpus language)"]
    Router -->|Typo / Unit mismatch| Normalize["5. Normalization Module<br>(Spellcheck & unit normalization)"]

    %% Output
    MultiQuery --> Pinecone[("Pinecone Vector Store")]
    SelfQuery --> Pinecone
    Decomp --> Pinecone
    Translate --> Pinecone
    Normalize --> Pinecone
```

---

## 2. Query Transformation Patterns

### 2.1 Multi-Query Expansion
Generates multiple paraphrased versions of the query using an LLM, searches the vector store for all versions in parallel, and then merges and deduplicates the results. This boosts recall by overcoming minor semantic or phrasing differences.

```python
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.retrievers import MultiQueryRetriever
from langchain_pinecone import PineconeVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings

# Inits
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")
vectorstore = PineconeVectorStore(index_name="coffeeindex", embedding=embedding, namespace="docs", text_key="text")

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ.get("GEMINI_API_KEY"),
    temperature=0
)

base_retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# Multi-Query setup
multi_retriever = MultiQueryRetriever.from_llm(
    retriever=base_retriever,
    llm=llm,
    include_original=True
)

query = "What are the health benefits of turmeric coffee?"
docs = multi_retriever.get_relevant_documents(query)
print(f"Retrieved {len(docs)} unique documents using Multi-Query Expansion.")
```

### 2.2 Self-Query Retrieval
Uses an LLM to parse natural language queries, separating them into a semantic search query and structured metadata filters (like `heading_keywords` or ingestion timestamps). It translates natural requests (e.g., "Show recent turmeric coffee entries") directly into Pinecone metadata query filters.

```python
from langchain.chains.query_constructor.base import AttributeInfo
from langchain.retrievers import SelfQueryRetriever

# Define metadata schema fields
metadata_field_info = [
    AttributeInfo(
        name="heading_keywords",
        description="List of keywords present in headings (e.g., turmeric, saffron, ashwagandha)",
        type="list[string]",
    ),
    AttributeInfo(
        name="ts",
        description="Unix ingestion timestamp (seconds since epoch)",
        type="integer",
    )
]

self_query_retriever = SelfQueryRetriever.from_llm(
    llm=llm,
    vectorstore=vectorstore,
    document_contents="Indian coffee recipes and variants",
    metadata_field_info=metadata_field_info,
    enable_limit=True
)

query = "Show recent saffron coffee entries"
docs = self_query_retriever.get_relevant_documents(query)
print(f"Retrieved {len(docs)} filtered documents.")
```

### 2.3 Sub-Question Decomposition
Decomposes complex, multi-part questions (e.g., comparison queries) into sub-questions, executes searches for each sub-question, and aggregates the retrieved results.

```python
from langchain.prompts import PromptTemplate

decomp_prompt = PromptTemplate.from_template(
    "Decompose the following complex question into 2-4 concise sub-questions that need to be answered "
    "to address the original request. Return one question per line.\nOriginal Question: {question}"
)

decomp_retriever = MultiQueryRetriever.from_llm(
    retriever=vectorstore.as_retriever(search_kwargs={"k": 5}),
    llm=llm,
    prompt=decomp_prompt,
    include_original=True
)

query = "Compare turmeric coffee vs saffron coffee for health effects and taste"
docs = decomp_retriever.get_relevant_documents(query)
print(f"Decomposed retrieval returned {len(docs)} documents.")
```

### 2.4 Translation
Ensures queries written in other languages match document indices stored in English.

```python
from langchain.chains import LLMChain

translate_prompt = PromptTemplate.from_template("Translate the following text to English, keeping its core meaning: {text}")
translate_chain = LLMChain(llm=llm, prompt=translate_prompt)

raw_query = "क्या केसर कॉफी मीठी होती है?"  # Hindi
query_english = translate_chain.run({"text": raw_query})

docs = base_retriever.get_relevant_documents(query_english)
print(f"Translated query: '{query_english}'. Retrieved {len(docs)} documents.")
```

### 2.5 Normalization
Applies cleaning heuristics to correct typos, normalize metric abbreviations, and standardize brew units.

```python
import re

def normalize_query(q: str) -> str:
    # Standardize Celsius and Milligrams
    q = q.replace("celcius", "celsius").replace("miligrams", "milligrams")
    q = re.sub(r"\bdeg\b", "degrees", q)
    q = re.sub(r"\b(\d+)\s*(deg|°c)\b", r"\1 °C", q, flags=re.I)
    return q

raw_q = "brew at 90 deg celcius for ashwagandha coffe"
clean_q = normalize_query(raw_q)
docs = base_retriever.get_relevant_documents(clean_q)
print(f"Normalized query: '{clean_q}'. Retrieved {len(docs)} documents.")
```
