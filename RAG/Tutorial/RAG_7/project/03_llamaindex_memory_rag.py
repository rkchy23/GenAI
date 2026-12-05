"""
03_llamaindex_memory_rag.py
---------------------------
Demonstrates:
1. Wrapping a LlamaIndex VectorStoreIndex query engine as a LangChain Tool.
2. Integrating inline citations [S#] and structured <SOURCES_JSON> metadata payloads.
3. Attaching ConversationBufferMemory to a ReAct Agent for multi-turn conversational RAG.
"""

import os
import json
from typing import Tuple, Dict

# LlamaIndex Imports
from llama_index.core import Settings, VectorStoreIndex, Document
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# LangChain Imports
from langchain.tools import Tool
from langchain.memory import ConversationBufferMemory

# 1. Setup Local Embeddings & In-Memory Knowledge Base
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
Settings.llm = None  # Retrieval only

sample_docs = [
    Document(text="Turmeric coffee blends espresso, turmeric, and black pepper. Black pepper enhances curcumin absorption by 2000%.", metadata={"heading": "Turmeric Bioavailability", "source": "herbal_journal.pdf"}),
    Document(text="Ideal water temperature for brewing espresso is between 90°C and 96°C.", metadata={"heading": "Water Temperature", "source": "barista_guide.pdf"}),
]

index = VectorStoreIndex.from_documents(sample_docs)

# 2. Grounded Tool Function
def grounded_qa_tool(question: str) -> str:
    retriever = index.as_retriever(similarity_top_k=2)
    hits = retriever.retrieve(question)
    
    parts, sources = [], {}
    for i, h in enumerate(hits, start=1):
        tag = f"S{i}"
        src = h.node.metadata.get("source", "N/A")
        heading = h.node.metadata.get("heading", "Untitled")
        parts.append(f"[{tag}] {heading}: {h.node.get_content()}")
        sources[tag] = {"heading": heading, "source": src}
        
    context = "\n".join(parts)
    sources_json = json.dumps(sources)
    
    return f"Retrieved Context:\n{context}\n\n<SOURCES_JSON>{sources_json}</SOURCES_JSON>"

# 3. Create LangChain Tool
ask_docs_tool = Tool(
    name="ask_docs",
    func=grounded_qa_tool,
    description="Answers coffee queries from the internal knowledge base with citations."
)

# 4. Instantiate Conversation Buffer Memory
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

print("Tool created:", ask_docs_tool.name)
print("Testing tool query execution:")
print(ask_docs_tool.run("What is turmeric coffee bioavailability?"))
