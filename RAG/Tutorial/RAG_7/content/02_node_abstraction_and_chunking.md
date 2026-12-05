# Module 2: Node Abstraction & Chunking Strategies

In this module, we examine the **Node**—the foundational Lego block of knowledge in LlamaIndex. We explore node metadata, relationship tracking across documents, and evaluate standard fixed-size chunking versus advanced semantic chunking.

---

## 1. What is a Node?

In LlamaIndex, a **Node** represents a discrete chunk of text (or multimodal data) derived from a parent Document, enriched with key-value metadata and structural relationship links.

```mermaid
graph TD
    subgraph Node Anatomy [Node Component Anatomy]
        Text[Content Payload: 'Turmeric coffee...']
        Meta["Metadata Dictionary: {'file_name': 'coffee.pdf', 'page': 12, 'heading': 'Recipes'}"]
        ID["Node ID: 'node-abc-123'"]
        Rels["Relationships: {PARENT: 'doc-001', PREV: 'node-122', NEXT: 'node-124'}"]
        Vec["Embedding Vector: [0.014, -0.082, 0.412, ...]"]
    end
```

### Sticky Analogy: The Flashcard System
Think of raw documents as a heavy 500-page textbook. A **Node** is a single flashcard extracted from that book. You don't copy the whole book onto one card; instead, you write a concise chunk of text on the front, and stamp metadata (page number, chapter title, keywords, index fingerprint) on the back.

---

## 2. Nodes Across Different Index Types

Nodes behave differently depending on the index architecture wrapping them:

| Index Type | Node Role & Payload | Typical Metadata / Structure |
| :--- | :--- | :--- |
| **VectorStoreIndex** | Standard chunk of text (300–500 words). | Contains a 768-d or 1536-d dense embedding vector for semantic search. |
| **SummaryIndex** | Pre-computed summary of a section or full document. | Summary string + source document pointer. |
| **KeywordTableIndex** | Extracted list of key terms mapped to chunk references. | `{"keywords": ["ashwagandha", "adaptogen"], "chunk_ref": "node-10"}` |
| **TreeIndex** | Hierarchical parent-child nodes. | Parent nodes store higher-level section summaries; child nodes store detailed paragraphs. |

---

## 3. Fixed-Size Chunking vs. Semantic Chunking

Chunking strategy directly dictates retrieval quality. LlamaIndex supports both deterministic sentence splitting and context-aware semantic chunking.

```mermaid
flowchart TD
    subgraph Standard Chunking [SentenceSplitter]
        Raw1[Raw Text] --> Split1[Split by fixed token length e.g. 512 tokens]
        Split1 --> Overlap1[Add fixed overlap e.g. 64 tokens]
        Overlap1 --> Output1[Deterministic Fixed Chunks]
    end

    subgraph Semantic Chunking [SemanticSplitterNodeParser]
        Raw2[Raw Text] --> Window[Sliding Window Sentence Embeddings]
        Window --> Dist[Calculate Distance Between Adjacent Windows]
        Dist --> Break{"Semantic Breakpoint?<br>(Difference > Percentile Threshold)"}
        Break -->|Yes| Cut[Create Natural Chunk Boundary]
        Break -->|No| Merge[Keep Sentences Together]
    end

    style Standard Chunking fill:#f9f,stroke:#333,stroke-width:1px
    style Semantic Chunking fill:#bbf,stroke:#333,stroke-width:1px
```

### 1. Standard Sentence Splitter Code
```python
from llama_index.core import SimpleDirectoryReader, Settings, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

Settings.embed_model = HuggingFaceEmbedding("sentence-transformers/all-MiniLM-L6-v2")
Settings.llm = None  # Retrieval only

docs = SimpleDirectoryReader("./coffee_docs", required_exts=[".pdf"]).load_data()

# Fixed token/sentence splitter
parser = SentenceSplitter(chunk_size=512, chunk_overlap=64)
nodes = parser.get_nodes_from_documents(docs)

print(f"Generated {len(nodes)} standard nodes.")
```

### 2. Advanced Semantic Splitter Code
```python
from llama_index.core.node_parser import SemanticSplitterNodeParser

# Meaning-aware splits based on semantic shifts
semantic_parser = SemanticSplitterNodeParser(
    embed_model=Settings.embed_model,
    buffer_size=3,
    breakpoint_percentile_threshold=95
)

semantic_nodes = semantic_parser.get_nodes_from_documents(docs)
print(f"Generated {len(semantic_nodes)} semantic boundary nodes.")
```

---

## 4. Inspecting Node Attributes Programmatically

LlamaIndex allows developers to inspect node internals, including relationship pointers and custom metadata:

```python
def peek_node_details(node):
    print("Node ID    :", node.node_id)
    print("Content    :", node.get_content()[:120], "...")
    print("Metadata   :", node.metadata)
    print("Relationships:", node.relationships)

# Example output snippet:
# Node ID    : 8a41c2e4-9981-4df2-b102-12f8e91024aa
# Content    : Turmeric coffee (golden latte) blends coffee with turmeric and spices...
# Metadata   : {'file_path': 'coffee.pdf', 'page_label': '3'}
# Relationships: {<NodeRelationship.SOURCE: '1'>: RelatedNodeInfo(node_id='doc-99')}
```
