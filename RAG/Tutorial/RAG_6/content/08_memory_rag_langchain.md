# Module 8: LangChain Memory RAG Pipeline

In this module, we implement a Memory-RAG pipeline using LangChain. We will leverage `RunnableWithMessageHistory` to manage multi-turn conversations separately from documents, retrieving grounded knowledge from Pinecone while keeping conversation context intact.

---

## 1. Dialogue Memory RAG Flow (Block Diagram)

Below is the module-wise block diagram of the LangChain Memory RAG pipeline:

```mermaid
flowchart TD
    UserQuery["User Query"] --> BaseChain["1. Core LCEL Chain Wrapper"]
    
    %% History Retrieval
    BaseChain -->|Lookup session_id| HistoryManager["2. History Store Module<br>(RunnableWithMessageHistory)"]
    HistoryManager -->|Fetch prior turns| ChatHistory[("In-Memory Chat History")]
    
    %% DB Retrieval
    UserQuery -->|Query Vector| PineconeSearch["3. Pinecone Retrieval Module<br>(vstore_docs.as_retriever)"]
    PineconeSearch -->|Top-k Documents| PromptFormatter["4. Prompt Construction Module<br>(Fills context_block + history)"]
    
    ChatHistory --> PromptFormatter
    UserQuery --> PromptFormatter
    
    PromptFormatter -->|Formatted Prompt| GeminiLLM["5. Model Generation Module<br>(Gemini-1.5-Flash)"]
    GeminiLLM -->|Generate Text Response| Response["Output Answer"]
    
    Response -->|Append turn| ChatHistory
    UserQuery -->|Append turn| ChatHistory
```

---

## 2. In-Memory Chat History Management

`RunnableWithMessageHistory` wraps an execution chain and manages conversational state by session ID. When a call is invoked, it retrieves prior messages from a history store and injects them into the designated `MessagesPlaceholder` slot in the prompt. It also automatically appends the user query and LLM response to the history store.

---

## 3. Implementation Code

Below is the complete implementation of the stateful Memory-RAG pipeline:

```python
import os
from pathlib import Path
from textwrap import shorten

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Pinecone as LC_Pinecone
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

# 1. Config
INDEX_NAME = "coffeeindex"
DOCS_NS = "docs"
USER_ID = "user_001"

# Load Keys
PINECONE_API_KEY = Path("api_key.txt").read_text(encoding="utf-8").strip()
GEMINI_KEY = Path("gemini_key.txt").read_text(encoding="utf-8").strip()

# Initialize models and vector store
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=GEMINI_KEY,
    transport="rest",
    temperature=0
)
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L6-v2")
vstore_docs = LC_Pinecone.from_existing_index(index_name=INDEX_NAME, embedding=embedding, namespace=DOCS_NS)

# Context formatting helper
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

# 2. History Storage setup
_histories = {}
def get_session_history(session_id: str) -> ChatMessageHistory:
    if session_id not in _histories:
        _histories[session_id] = ChatMessageHistory()
    return _histories[session_id]

# 3. Prompt construction with placeholders
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful coffee expert. Use ONLY CONTEXT to answer.\n"
               "If not in CONTEXT, say: I don't know from the provided documents.\n"
               "Cite sources by [DocID] and keep answers concise."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "QUESTION:\n{query}\n\nCONTEXT:\n{context_block}")
])

# Assemble base LCEL chain
base_chain = prompt | llm

# Wrap with history manager
chain_with_history = RunnableWithMessageHistory(
    base_chain,
    get_session_history,
    input_messages_key="query",
    history_messages_key="history"
)

# 4. Retrieval & Query orchestration
def retrieve_docs(q: str, k: int = 8):
    retr = vstore_docs.as_retriever(search_kwargs={"k": k})
    return retr.get_relevant_documents(q)

def ask(query: str, k: int = 8, session_id: str = USER_ID):
    docs = retrieve_docs(query, k=k)
    ctx = format_context_block(docs)
    resp = chain_with_history.invoke(
        {"query": query, "context_block": ctx},
        config={"configurable": {"session_id": session_id}}
    )
    answer = getattr(resp, "content", resp)
    print(f"\nAssistant:\n{answer}\n")
    return docs, answer

# Try a sample turn
if __name__ == "__main__":
    print("Starting Memory-RAG system...")
    ask("What is beaten coffee and its typical ratio?", k=6)
```
