"""
Runnable Python script demonstrating Ingestion, MultiQuery Expansion, and Re-ranking in LangChain.
"""

import os
from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, UnstructuredHTMLLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain.retrievers import MultiQueryRetriever
from langchain_google_genai import ChatGoogleGenerativeAI
from sentence_transformers import CrossEncoder

def get_key(filepath, env_name):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read().strip()
    return os.environ.get(env_name, "")

PINECONE_API_KEY = get_key("api_key.txt", "PINECONE_API_KEY")
GEMINI_API_KEY = get_key("gemini_api_key.txt", "GEMINI_API_KEY")

# 1. Loading & Splitting Docs (Simulated with fallback)
html_dir = Path("coffee_pages")
chunks = []
if html_dir.exists():
    try:
        loader = DirectoryLoader(str(html_dir), glob="**/*.html", loader_cls=UnstructuredHTMLLoader)
        docs = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_documents(docs)
        print(f"Loaded {len(docs)} documents and split into {len(chunks)} chunks.")
    except Exception as e:
        print(f"Failed to load documents: {e}")
else:
    print(f"Directory '{html_dir}' not found. Skipping file loading.")

# Setup models
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")

# Vector Store
if PINECONE_API_KEY:
    os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
    try:
        vectorstore = PineconeVectorStore(index_name="coffeeindex", embedding=embedding, text_key="text", namespace="docs")
        base_retriever = vectorstore.as_retriever(search_kwargs={"k": 10})
    except Exception as e:
        print(f"Vector Store connection failed: {e}")
        vectorstore = None
        base_retriever = None
else:
    vectorstore = None
    base_retriever = None

# LLM
if GEMINI_API_KEY:
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=GEMINI_API_KEY, temperature=0)
else:
    llm = None

# CrossEncoder Reranker
print("Initializing Cross-Encoder...")
try:
    reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-2-v2")
except Exception as e:
    print(f"Failed to initialize Cross-Encoder: {e}")
    reranker = None

# Query Transformation and Retrieval demonstration
query = "What is Ashwagandha coffee and its benefits?"

if base_retriever and llm:
    # 2. Multi-Query Expansion
    multi_retriever = MultiQueryRetriever.from_llm(retriever=base_retriever, llm=llm, include_original=True)
    print(f"Running Multi-Query Expansion for: '{query}'...")
    try:
        retrieved_docs = multi_retriever.get_relevant_documents(query)
        print(f"Multi-Query retrieved {len(retrieved_docs)} unique documents.")
    except Exception as e:
        print(f"Multi-Query search failed: {e}")
        retrieved_docs = []
else:
    # Fallback mock documents
    from langchain.schema import Document
    print("Using mock documents for demo...")
    retrieved_docs = [
        Document(page_content="Ashwagandha coffee is an adaptogenic beverage that helps lower stress.", metadata={"source": "article1.html"}),
        Document(page_content="Traditional beaten coffee requires milk, sugar, and instant coffee whipped together.", metadata={"source": "recipe.html"}),
        Document(page_content="Ashwagandha root has calming benefits and is used in herbal teas and coffee mixes.", metadata={"source": "benefits.html"})
    ]

# 3. Re-ranking
if reranker and retrieved_docs:
    print("\n--- Running Cross-Encoder Reranking ---")
    pairs = [(query, doc.page_content) for doc in retrieved_docs]
    scores = reranker.predict(pairs)
    ranked = sorted(zip(retrieved_docs, scores), key=lambda x: x[1], reverse=True)
    
    print("\nReranked Results:")
    for i, (doc, score) in enumerate(ranked[:3], 1):
        print(f"{i}. Score: {score:.4f} | Src: {doc.metadata.get('source')} | Text: {doc.page_content[:100]}...")
