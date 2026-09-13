# Module 3: Knowledge Ingestion with LangChain

In this module, we will explore the ingestion pipeline using LangChain, covering document loading, recursive text splitting, embedding generation, and indexing vector representations into a Pinecone store.

---

## 1. Ingestion Pipeline Flow (Module-Wise Block Diagram)

Below is the module-wise block diagram of the LangChain knowledge ingestion workflow:

```mermaid
flowchart LR
    Folder["coffee_pages/<br>(HTML files on disk)"] -->|DirectoryLoader| Loader["1. Document Loader Module<br>(UnstructuredHTMLLoader)"]
    Loader -->|List of raw Documents| Splitter["2. Text Splitting Module<br>(RecursiveCharacterTextSplitter)"]
    Splitter -->|Chunked Documents| Embedding["3. Embedding Model Module<br>(HuggingFace / MiniLM)"]
    Embedding -->|Dense Vectors (384-dim)| PineconeStore["4. Vector Indexing Module<br>(PineconeVectorStore)"]
    PineconeStore -.-> PineconeDB[("Pinecone Vector DB<br>(coffeeindex)")]
```

---

## 2. Ingestion Walkthrough & Components

### 2.1 Document Loaders
LangChain abstracts document parsing using specialized `DocumentLoader` classes. Instead of writing custom file-parsing scripts, we can load files from directories, databases, Notion, Slack, or web pages directly into standard `Document` objects.

```python
from langchain_community.document_loaders import DirectoryLoader, UnstructuredHTMLLoader

# Load all HTML files from coffee_pages/ folder into LangChain Documents
loader = DirectoryLoader(
    "coffee_pages",
    glob="**/*.html",
    loader_cls=UnstructuredHTMLLoader
)
docs = loader.load()
print("Loaded Documents:", len(docs))
```

### 2.2 Document Splitting (Chunking)
LangChain provides splitters to break documents into smaller semantic units:
- **`RecursiveCharacterTextSplitter`**: Recursively splits text by natural boundaries—paragraphs, sentences, and words—to preserve contextual groupings.
- **Chunk Size & Overlap**: Defines the target length of each chunk and introduces an overlap (shared content between consecutive chunks) to prevent context loss at chunk boundaries.

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Split loaded documents into chunks of 500 characters with 50 character overlap
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)
print("Total Chunks:", len(chunks))
```

### 2.3 Embedding Models
LangChain provides standard wrappers to calculate embeddings. Swapping embedding providers (e.g., from HuggingFace local models to OpenAI/Google API models) is accomplished simply by changing the initialization wrapper.

```python
from langchain_community.embeddings import HuggingFaceEmbeddings

# Initialize MiniLM-L6-v2 model (output dimension: 384)
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-MiniLM-L6-v2"
)

# Sanity check dimension size
sample_vector = embedding.embed_documents(["hello world"])[0]
print("Embedding Dimensions:", len(sample_vector))  # Expects 384
```

### 2.4 Indexing into Pinecone
`PineconeVectorStore` manages connection handles, handles upserts, formats document pages into Pinecone metadata payloads, and manages indexing namespaces automatically.

```python
import os
from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore

# Connection setup
PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")
pc = Pinecone(api_key=PINECONE_API_KEY)
INDEX_NAME = "coffeeindex"

# Create index if it does not exist
if INDEX_NAME not in [d["name"] for d in pc.list_indexes()]:
    pc.create_index(
        name=INDEX_NAME,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

# Vector store index creation from chunks
vectorstore = PineconeVectorStore.from_documents(
    chunks,
    embedding=embedding,
    index_name=INDEX_NAME,
    text_key="text",
    namespace="docs"
)
print("Successfully ingested chunks into Pinecone vector index.")
```
