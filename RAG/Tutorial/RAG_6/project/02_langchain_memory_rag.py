"""
Runnable Python script demonstrating Module 8: LangChain Memory RAG Pipeline.
"""

import os
from pathlib import Path
from textwrap import shorten

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Pinecone as LC_Pinecone
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

def get_key(filepath, env_name):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read().strip()
    return os.environ.get(env_name, "")

PINECONE_API_KEY = get_key("api_key.txt", "PINECONE_API_KEY")
GEMINI_API_KEY = get_key("gemini_api_key.txt", "GEMINI_API_KEY")

INDEX_NAME = "coffeeindex"
DOCS_NS = "docs"
USER_ID = "user_001"

# Initialize Models
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")

if PINECONE_API_KEY:
    os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
    try:
        vstore_docs = LC_Pinecone.from_existing_index(index_name=INDEX_NAME, embedding=embedding, namespace=DOCS_NS)
    except Exception:
        vstore_docs = None
else:
    vstore_docs = None

if GEMINI_API_KEY:
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=GEMINI_API_KEY, transport="rest", temperature=0)
else:
    llm = None

# Format helper
def format_context_block(docs, max_chars=400):
    if not docs:
        return "(no context)"
    lines = []
    for d in docs:
        md = d.metadata or {}
        did = md.get("doc_id") or f"{md.get('file_name','src')}#{md.get('chunk_id','?')}"
        clean = (d.page_content or "").replace("\n", " ")
        lines.append(f"[{did}] {shorten(clean, max_chars, placeholder=' ...')}")
    return "\n".join(lines)

# History store setup
_histories = {}
def get_session_history(session_id: str) -> ChatMessageHistory:
    if session_id not in _histories:
        _histories[session_id] = ChatMessageHistory()
    return _histories[session_id]

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful coffee expert. Use ONLY CONTEXT to answer the query.\n"
               "If not in CONTEXT, say: I don't know from the provided documents.\n"
               "Cite sources by [DocID] and keep answers concise."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "QUESTION:\n{query}\n\nCONTEXT:\n{context_block}")
])

# Assemble Chain
if llm:
    base_chain = prompt | llm
    chain_with_history = RunnableWithMessageHistory(
        base_chain,
        get_session_history,
        input_messages_key="query",
        history_messages_key="history"
    )
else:
    chain_with_history = None

def retrieve_docs(q: str, k: int = 8):
    if vstore_docs:
        try:
            retr = vstore_docs.as_retriever(search_kwargs={"k": k})
            return retr.get_relevant_documents(q)
        except Exception:
            pass
    # fallback mock
    from langchain.schema import Document
    return [
        Document(page_content="Beaten coffee is whipped coffee made by mixing instant coffee, sugar, and a few drops of hot water until it forms a thick frothy paste.", metadata={"doc_id": "beaten_coffee.html"}),
        Document(page_content="The typical ratio for beaten coffee is 1 tablespoon of instant coffee to 1-2 tablespoons of sugar.", metadata={"doc_id": "ratio.html"})
    ]

def ask(query: str, k: int = 8, session_id: str = USER_ID):
    docs = retrieve_docs(query, k=k)
    ctx = format_context_block(docs)
    
    if chain_with_history:
        try:
            resp = chain_with_history.invoke(
                {"query": query, "context_block": ctx},
                config={"configurable": {"session_id": session_id}}
            )
            answer = getattr(resp, "content", resp)
        except Exception as e:
            answer = f"Error during generation: {e}"
    else:
        answer = "Gemini Key Missing (Simulation Mode). Retrieved context:\n" + ctx
        
    print(f"\nAssistant:\n{answer}\n")
    return docs, answer

if __name__ == "__main__":
    print("Coffee Memory-RAG. Type 'exit' to quit.\n")
    while True:
        try:
            q = input("You: ").strip()
            if q.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break
            if not q:
                continue
            ask(q, k=8, session_id=USER_ID)
        except (KeyboardInterrupt, EOFError):
            break
