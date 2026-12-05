"""
01_llamaindex_basic_setup.py
----------------------------
Demonstrates:
1. Setting up LlamaIndex global Settings with Embeddings & LLM.
2. Loading document data.
3. Constructing VectorStoreIndex, SummaryIndex, KeywordTableIndex, and TreeIndex.
4. Peeking into Node objects, metadata, and relationships.
"""

import os
from textwrap import shorten
from llama_index.core import (
    Settings,
    Document,
    VectorStoreIndex,
    SummaryIndex,
    KeywordTableIndex,
    TreeIndex,
)
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# 1. Global Model Settings (Using local embeddings for node inspection without API keys)
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
Settings.llm = None  # Disable generation for retrieval-only step

# 2. Sample Document Data
documents = [
    Document(
        text="Turmeric coffee (golden latte) blends espresso with turmeric, ginger, and cinnamon; peppery and warming.",
        metadata={"category": "recipes", "heading": "Turmeric Coffee Overview"}
    ),
    Document(
        text="Ashwagandha root extract is added to adaptogenic coffee brews to mitigate caffeine jitters and reduce stress.",
        metadata={"category": "herbal", "heading": "Adaptogens in Coffee"}
    ),
    Document(
        text="Brewing temperature: light roasts extract best at 92-96°C. Higher temperatures risk over-extracting bitter tannins.",
        metadata={"category": "brewing", "heading": "Temperature Guidelines"}
    ),
    Document(
        text="Espresso brewing uses fine grind sizes, 9 bars of pressure, and 25-30 second extraction windows for high body.",
        metadata={"category": "brewing", "heading": "Espresso Parameters"}
    ),
]

# 3. Construct Multiple Index Types
print("Building LlamaIndex multi-lens structures...")
vec_index = VectorStoreIndex.from_documents(documents)
sum_index = SummaryIndex.from_documents(documents)
kw_index  = KeywordTableIndex.from_documents(documents)
tree_index = TreeIndex.from_documents(documents)

# 4. Node Peek Utility Function
def peek_node(index, query: str):
    retriever = index.as_retriever(similarity_top_k=1)
    hits = retriever.retrieve(query)
    if not hits:
        print(f"No node hit for query: '{query}'")
        return
    node = hits[0].node
    node_id = getattr(node, "node_id", getattr(node, "id_", "N/A"))
    print(f"\n[{index.__class__.__name__}] Query: '{query}'")
    print("  Node ID   :", node_id)
    print("  Content   :", shorten(node.get_content(), width=100, placeholder=" ..."))
    print("  Metadata  :", node.metadata)
    print("  Relationships:", list(node.relationships.keys()) if hasattr(node, "relationships") else "--")

# 5. Inspect Nodes across Index Lenses
peek_node(vec_index, "What is turmeric coffee?")
peek_node(sum_index, "Summarize coffee brewing guidelines")
peek_node(kw_index, "Ashwagandha")
peek_node(tree_index, "brewing temperature")

print("\nSetup & Node Inspection Completed Successfully.")
