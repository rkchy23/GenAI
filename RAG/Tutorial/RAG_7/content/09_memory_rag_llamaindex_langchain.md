# Module 9: Memory RAG Architecture (LlamaIndex + LangChain)

In this module, we construct a production-grade **Memory RAG** system that combines LlamaIndex's grounded retrieval with LangChain's conversational memory and agentic decision execution.

---

## 1. The 3-Layer Mental Model

```mermaid
graph TD
    subgraph Layer 1 [1. Embedding & LLM Layer]
        Embed[Google GenAI text-embedding-004<br>768 Dimensions]
        LLM[Gemini 1.5 Flash<br>Temp=0.2, Compact Synthesis]
    end

    subgraph Layer 2 [2. Data & Index Layer]
        PineconeDB[(Pinecone Vector DB<br>Index: coffee-hybrid)]
        Schema[Schema: 768-d vectors<br>Text Key: 'text'<br>Metadata: heading, file_path]
    end

    subgraph Layer 3 [3. Query Tool & Agent Layer]
        Tool[LangChain Tool: ask_docs<br>LlamaIndex Grounded Synthesizer]
        Memory[ConversationBufferMemory<br>Rolling Multi-Turn History]
        Agent[LangChain ReAct Agent<br>ChatGoogleGenerativeAI]
    end

    Embed --> Schema --> PineconeDB
    LLM --> Tool --> Agent
    Memory --> Agent
```

1. **Layer 1: Embedding & LLM Layer**: Configures `text-embedding-004` (768-d) and `gemini-1.5-flash` with low temperature (0.2) for deterministic, grounded answers.
2. **Layer 2: Data & Index Layer**: Stores 768-d vector embeddings in Pinecone under the `coffee-hybrid` index with rich metadata tags (`heading`, `source`).
3. **Layer 3: Query Tool & Agent Layer**: Wraps LlamaIndex retrieval into an `ask_docs` tool, which is managed by a LangChain ReAct agent paired with `ConversationBufferMemory`.

---

## 2. End-to-End Query Execution Dataflow

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Agent as LangChain Agent
    participant Memory as ConversationBufferMemory
    participant Tool as ask_docs (LlamaIndex)
    participant Pinecone as Pinecone Index
    participant LLM as Gemini LLM Synthesizer

    User->>Agent: "What is turmeric coffee?"
    Agent->>Memory: Fetch chat history
    Memory-->>Agent: History turns (if any)
    Agent->>Agent: Decide to call tool 'ask_docs'
    Agent->>Tool: Execute ask_docs("What is turmeric coffee?")
    Tool->>Pinecone: Semantic query vector search (004)
    Pinecone-->>Tool: Return Top-5 candidate nodes
    Tool->>LLM: Synthesize grounded prompt + citations [S#]
    LLM-->>Tool: Return answer text + inline citations
    Tool-->>Agent: Return text + <SOURCES_JSON> payload
    Agent->>Memory: Append user turn & agent response
    Agent-->>User: Deliver grounded answer with interactive sources
```

---

## 3. Production Python Script Implementation

The following complete Python script implements a multi-turn Memory RAG agent combining LlamaIndex and LangChain:

```python
import os
import json
import textwrap
from typing import Tuple, Dict

# 1. LlamaIndex Imports
from pinecone import Pinecone
from llama_index.core import Settings, VectorStoreIndex
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding

# 2. LangChain Imports
from langchain.tools import Tool
from langchain.agents import create_react_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI

# ================= 1. EMBEDDING & LLM LAYER =================
Settings.embed_model = GoogleGenAIEmbedding(
    model_name="models/text-embedding-004",
    api_key=os.environ["GEMINI_API_KEY"]
)
Settings.llm = GoogleGenAI(
    model="gemini-1.5-flash",
    temperature=0.2,
    max_tokens=600,
    api_key=os.environ["GEMINI_API_KEY"]
)

agent_llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.2,
    google_api_key=os.environ["GEMINI_API_KEY"]
)

# ================= 2. DATA & INDEX LAYER =================
pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
pc_index = pc.Index("coffee-hybrid")
vstore = PineconeVectorStore(pinecone_index=pc_index, text_key="text")
li_index = VectorStoreIndex.from_vector_store(vstore)

# ================= 3. LLAMAINDEX RETRIEVAL TOOL =================
FALLBACK_STR = "No support in retrieved context."

def _grounded_qa(question: str, k: int = 5) -> Tuple[str, Dict]:
    hits = li_index.as_retriever(similarity_top_k=k).retrieve(question)
    
    parts, sources_map = [], {}
    for i, h in enumerate(hits, start=1):
        tag = f"S{i}"
        md = h.node.metadata or {}
        heading = md.get("heading") or md.get("title") or "Untitled"
        src = md.get("file_path") or md.get("url") or "N/A"
        snippet = h.node.get_content()[:800]
        
        parts.append(f"[{tag}] {heading}\n{snippet}")
        sources_map[tag] = {"heading": heading, "source": src}
        
    context = "\n\n---\n\n".join(parts) if parts else "(no results)"
    
    prompt = f"""You are a specialty-coffee expert.

RULES:
- Use ONLY the CONTEXT below.
- If unsupported, reply exactly: "{FALLBACK_STR}"
- Add inline citations like [S1], [S2] matching context tags.

QUESTION:
{question}

CONTEXT:
{context}
"""
    answer = Settings.llm.complete(prompt).text.strip()
    return answer, sources_map

def ask_docs_wrapper(question: str) -> str:
    answer, sources = _grounded_qa(question)
    src_json = json.dumps(sources, ensure_ascii=False)
    return f"{answer}\n\n<SOURCES_JSON>{src_json}</SOURCES_JSON>"

ask_docs_tool = Tool(
    name="ask_docs",
    func=ask_docs_wrapper,
    description="Answer questions strictly from the coffee knowledge base. Outputs inline citations [S#] and <SOURCES_JSON>."
)

# ================= 4. LANGCHAIN AGENT & MEMORY =================
prompt = ChatPromptTemplate.from_messages([
    ("system", f"You are a helpful assistant. Use 'ask_docs' for coffee queries. If tool returns '{FALLBACK_STR}', ask for clarification."),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
agent = create_react_agent(agent_llm, tools=[ask_docs_tool], prompt=prompt)
executor = AgentExecutor(agent=agent, tools=[ask_docs_tool], memory=memory, verbose=False)

# Multi-turn interaction
resp1 = executor.invoke({"input": "What is turmeric coffee?"})
print("Turn 1 Response:\n", textwrap.fill(resp1["output"], 100))

resp2 = executor.invoke({"input": "What is the recommended brewing temperature for it?"})
print("\nTurn 2 Response (Using Memory):\n", textwrap.fill(resp2["output"], 100))
```
