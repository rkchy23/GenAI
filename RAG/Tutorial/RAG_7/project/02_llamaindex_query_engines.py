"""
02_llamaindex_query_engines.py
------------------------------
Demonstrates:
1. RouterQueryEngine for dynamic query dispatching.
2. SubQuestionQueryEngine for comparative question decomposition.
3. Hybrid Search using QueryFusionRetriever.
"""

import os
from llama_index.core import (
    Settings,
    Document,
    VectorStoreIndex,
    KeywordTableIndex,
    get_response_synthesizer
)
from llama_index.core.tools import QueryEngineTool, ToolMetadata
from llama_index.core.selectors import LLMSingleSelector
from llama_index.core.query_engine import RouterQueryEngine, SubQuestionQueryEngine
from llama_index.core.retrievers import QueryFusionRetriever
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# 1. Global Settings Setup
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Sample Documents
docs = [
    Document(text="Turmeric coffee is an anti-inflammatory beverage combining espresso with turmeric and black pepper.", metadata={"category": "recipes"}),
    Document(text="Saffron coffee uses premium saffron strands steeped in hot espresso, providing rich aroma and digestive support.", metadata={"category": "recipes"}),
    Document(text="Ideal pour-over brewing water temperature is 93°C with a 1:16 coffee-to-water ratio.", metadata={"category": "technical"}),
]

# 2. Build Vector & Keyword Indexes
vec_index = VectorStoreIndex.from_documents(docs)
kw_index  = KeywordTableIndex.from_documents(docs)

# 3. Hybrid Search Setup (QueryFusionRetriever)
sem_ret = vec_index.as_retriever(similarity_top_k=3)
kw_ret  = kw_index.as_retriever(similarity_top_k=3)

hybrid_retriever = QueryFusionRetriever(
    retrievers=[sem_ret, kw_ret],
    similarity_top_k=3,
    mode="reciprocal_rerank",
    use_async=False
)

print("Hybrid Retriever initialized successfully.")

# 4. Router Setup
qe_sem = vec_index.as_query_engine(similarity_top_k=3)
qe_kw  = kw_index.as_query_engine()

tools = [
    QueryEngineTool(
        query_engine=qe_sem,
        metadata=ToolMetadata(name="semantic_tool", description="Useful for conceptual queries, coffee recipes, and benefits.")
    ),
    QueryEngineTool(
        query_engine=qe_kw,
        metadata=ToolMetadata(name="keyword_tool", description="Useful for exact term matches and brewing temperature specifications.")
    )
]

print("Query Engine Tools registered:", [t.metadata.name for t in tools])
