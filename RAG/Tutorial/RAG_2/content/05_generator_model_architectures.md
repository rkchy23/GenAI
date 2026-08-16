<style>
    /* ===================================================
   Modern Markdown Documentation Theme
   Inspired by GitHub + VS Code Dark
=================================================== */

:root{
    --bg:#0d1117;
    --card:#161b22;
    --border:#30363d;

    --text:#e6edf3;
    --muted:#8b949e;

    --blue:#58a6ff;
    --green:#3fb950;
    --yellow:#d29922;
    --red:#f85149;
    --purple:#bc8cff;
    --cyan:#79c0ff;

    --code-bg:#161b22;
    --inline-code:#79c0ff;
}

body{
    background:var(--bg);
    color:var(--text);
    font-family:
        "Segoe UI",
        Roboto,
        Helvetica,
        Arial,
        sans-serif;

    line-height:1.8;
    max-width:1100px;
    margin:auto;
    padding:50px;
}

/* ===========================================
   HEADINGS
=========================================== */

h1{
    color:var(--blue);
    border-bottom:3px solid var(--blue);
    padding-bottom:12px;
    margin-top:60px;
    font-size:42px;
}

h2{
    color:var(--green);
    border-left:6px solid var(--green);
    padding-left:15px;
    margin-top:45px;
    font-size:30px;
}

h3{
    color:var(--yellow);
    margin-top:35px;
    font-size:24px;
}

h4{
    color:var(--purple);
    margin-top:30px;
}

/* ===========================================
   PARAGRAPH
=========================================== */

p{
    font-size:18px;
    color:var(--text);
}

/* ===========================================
   LISTS
=========================================== */

ul{
    margin-left:25px;
}

li{
    margin:10px 0;
}

/* ===========================================
   TABLES
=========================================== */

table{
    width:100%;
    border-collapse:collapse;
    margin:30px 0;
    overflow:hidden;
    border-radius:10px;
}

th{
    background:#1f6feb;
    color:white;
    padding:15px;
    text-align:left;
}

td{
    background:#161b22;
    padding:14px;
    border:1px solid #30363d;
}

tr:nth-child(even){
    background:#21262d;
}

/* ===========================================
   BLOCKQUOTE
=========================================== */

blockquote{
    border-left:6px solid var(--blue);
    background:#161b22;
    padding:20px;
    border-radius:8px;
    color:#c9d1d9;
    margin:25px 0;
}

/* ===========================================
   CODE BLOCK
=========================================== */

pre{
    background:var(--code-bg);
    border-radius:10px;
    border:1px solid var(--border);
    padding:20px;
    overflow:auto;
    font-size:15px;
}

code{
    font-family:
        Consolas,
        "Courier New",
        monospace;
}

:not(pre)>code{
    background:#21262d;
    color:var(--inline-code);
    padding:4px 8px;
    border-radius:6px;
}

/* ===========================================
   HORIZONTAL LINE
=========================================== */

hr{
    border:none;
    height:2px;
    background:#30363d;
    margin:60px 0;
}

/* ===========================================
   LINKS
=========================================== */

a{
    color:#58a6ff;
    text-decoration:none;
}

a:hover{
    text-decoration:underline;
}

/* ===========================================
   NOTES
=========================================== */

.note{
    background:#0f3d2e;
    border-left:6px solid #3fb950;
    padding:20px;
    border-radius:8px;
}

.warning{
    background:#472800;
    border-left:6px solid #d29922;
    padding:20px;
    border-radius:8px;
}

.danger{
    background:#4b1113;
    border-left:6px solid #f85149;
    padding:20px;
    border-radius:8px;
}

/* ===========================================
   SCROLLBAR
=========================================== */

::-webkit-scrollbar{
    width:10px;
}

::-webkit-scrollbar-thumb{
    background:#444;
    border-radius:10px;
}

::-webkit-scrollbar-track{
    background:#111;
}

/* ===========================================
   MERMAID DIAGRAMS STYLING (DARK MODE)
=========================================== */
.mermaid {
    background: #0d1117 !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363d;
    margin: 30px 0;
    display: flex;
    justify-content: center;
}

.mermaid svg {
    max-width: 100% !important;
    height: auto !important;
}

/* Nodes Background & Borders */
.mermaid .node rect,
.mermaid .node circle,
.mermaid .node polygon,
.mermaid .node path,
.mermaid .node ellipse {
    fill: #161b22 !important;
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}

/* Node Text Color */
.mermaid .node .label,
.mermaid .node text,
.mermaid .node span,
.mermaid .node div {
    color: #e6edf3 !important;
    fill: #e6edf3 !important;
}

/* Default Subgraphs (Clusters) */
.mermaid .cluster rect {
    fill: #0d1117 !important;
    stroke: #30363d !important;
    stroke-width: 2px !important;
}

.mermaid .cluster .label,
.mermaid .cluster text {
    fill: #8b949e !important;
    color: #8b949e !important;
    font-weight: bold !important;
}

/* Custom Colored Subgraphs (Red/Green) */
.mermaid .cluster[id*="Without_RAG"] rect,
.mermaid .cluster[id*="Static_Embeddings"] rect {
    fill: #2d1a1a !important;
    stroke: #f85149 !important;
}
.mermaid .cluster[id*="Without_RAG"] .label,
.mermaid .cluster[id*="Without_RAG"] text,
.mermaid .cluster[id*="Static_Embeddings"] .label,
.mermaid .cluster[id*="Static_Embeddings"] text {
    fill: #f85149 !important;
    color: #f85149 !important;
}

.mermaid .cluster[id*="With_RAG"] rect,
.mermaid .cluster[id*="Contextual_Embeddings"] rect {
    fill: #0f3d2e !important;
    stroke: #3fb950 !important;
}
.mermaid .cluster[id*="With_RAG"] .label,
.mermaid .cluster[id*="With_RAG"] text,
.mermaid .cluster[id*="Contextual_Embeddings"] .label,
.mermaid .cluster[id*="Contextual_Embeddings"] text {
    fill: #3fb950 !important;
    color: #3fb950 !important;
}

/* Connecting Lines & Arrows */
.mermaid .edgePath .path {
    stroke: #8b949e !important;
    stroke-width: 1.8px !important;
}

.mermaid .marker,
.mermaid marker {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}

/* Edge Labels (Text on Lines) */
.mermaid .edgeLabel text,
.mermaid .edgeLabel span {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
}

.mermaid .edgeLabel rect {
    fill: #0d1117 !important;
    stroke: none !important;
}

/* Timeline & Sequence Diagram Specifics */
.mermaid .actor {
    stroke: #30363d !important;
    fill: #161b22 !important;
}
.mermaid text.actor {
    fill: #e6edf3 !important;
    stroke: none !important;
}
.mermaid .actor-line {
    stroke: #30363d !important;
}
.mermaid .messageLine0,
.mermaid .messageLine1 {
    stroke: #8b949e !important;
}
.mermaid #arrowhead {
    fill: #8b949e !important;
}
.mermaid .note {
    fill: #161b22 !important;
    stroke: #30363d !important;
}
.mermaid .noteText {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
}
.mermaid .section {
    stroke: #30363d !important;
    fill: #0d1117 !important;
}

/* ===========================================
   CODE BLOCKS HIGH CONTRAST (DARK MODE FIX)
=========================================== */
pre, pre code {
    color: #e6edf3 !important;
}

/* Ensure variables, operators, and punctuation are readable in dark mode */
.token.operator,
.token.punctuation,
.token.property,
.token.variable,
.token.class-name,
.token.constant,
.token.symbol,
.token.tag,
.token.attr-name,
.token.selector,
.token.namespace,
.token.plain-text,
.hljs-variable,
.hljs-template-variable,
.hljs-attribute,
.hljs-tag,
.hljs-regexp,
.hljs-link,
.hljs-name,
.hljs-selector-id,
.hljs-selector-class,
.hljs-punctuation,
.hljs-operator {
    color: #e6edf3 !important;
}

.token.punctuation,
.hljs-punctuation {
    color: #8b949e !important; /* Muted grey for brackets/colons */
}
</style>

# Session 2: Generator Model Architectures

In a RAG pipeline, once context chunks are retrieved, the **Generator Engine** translates them into natural language answers. It is crucial to understand the structural differences between model components and architectures.

---

## Encoders and Decoders: The Building Blocks

At the core of deep learning language models are two fundamental components:

### 1. The Encoder
An **Encoder** takes input sequence data (e.g., text) and processes it to extract semantic features, compressing it into a dense numerical matrix (a latent vector). It "reads" and "digests" the input to capture relationships and vocabulary context globally.

### 2. The Decoder
A **Decoder** takes a dense representation (such as the output vector from an encoder) and generates a new token sequence (words) step-by-step. It "writes" or "speaks" using the extracted semantic map.

### Contextual Division in RAG
Be careful not to confuse the different neural models in a RAG pipeline:
* **The Retriever Side**: Uses an *Encoder-only* model (e.g., BERT or MiniLM) to transform chunks and queries into searchable vector embeddings.
* **The Generator Side**: Uses generative networks (*Decoder-only* or *Encoder-Decoder*) to process the retrieved context text and output a natural-language answer.

---

## Decoder-Only vs. Encoder-Decoder Architectures

The diagram below compares how decoder-only and encoder-decoder generators process input context and generate answers:

```mermaid
graph TD
    subgraph Decoder_Only ["Decoder-Only Generator (GPT-4, Gemini)"]
        direction TB
        Input1["Input Sequence:<br>[Context Chunks] + [User Query]"] -->|Tokenize & Embed| Embed1["Continuous Embedding Sequence"]
        Embed1 -->|Autoregressive Decode| Attn1["Self-Attention Block<br>(Processes reading & writing in one pass)"]
        Attn1 -->|Word by Word Continuation| Output1["Grounded Response"]
    end

    subgraph Encoder_Decoder ["Encoder-Decoder Generator (T5, BART)"]
        direction TB
        Input2["Input Sequence:<br>[Context Chunks] + [User Query]"] -->|Tokenize| Tokens2["Tokens"]
        Tokens2 --> Encoder2["Encoder Model Block"]
        Encoder2 -->|Digest Context| Latent["Dense Latent Vector<br>(Semantic Map of Context)"]
        Latent --> Decoder2["Decoder Model Block"]
        Decoder2 -->|Autoregressive Generation| Output2["Structured Summary / Response"]
    end

    class Decoder_Only,Encoder_Decoder defaultNode;
```

---

## 1. Decoder-Only Generator (GPT-Style)
Decoder-only models (like GPT-4, Llama, and Gemini) do not separate input reading from output writing.

### How it Works
* The model treats the entire prompt—the retrieved context, instructions, and user query—as **one continuous string of text**.
* This string is tokenized and projected into embedding coordinates.
* The model then generates a response **autoregressively**, predicting the next word based on all tokens that came before it. 
* It writes the answer as a direct continuation of the prompt.

### Analogy: The Chat History
It is like joining a chat conversation. You read the entire chat history (context + query) and immediately start writing the continuation, looking back at the text as you write.

---

## 2. Encoder-Decoder Generator (T5/BART Style)
Encoder-decoder models (like T5, BART, and Pegasus) split the task into two distinct, sequential operations.

### How it Works
* **Stage 1: Encoding**: The encoder reads the concatenated query and retrieved chunks, digesting the text to build a unified numerical map of the details. *No text is generated yet.*
* **Stage 2: Decoding**: The decoder receives the encoder's numerical map and generates the output sequence token by token.

### Analogy: The Research Notes
It is like writing a report. First, you read all the reference papers (context + query) and compile dense research notes (encoder state). Then, you put the source papers away and write your report solely using your research notes (decoder generation).

---

## Side-by-Side Comparison

| Feature | Decoder-Only Generator | Encoder-Decoder Generator |
| :--- | :--- | :--- |
| **Input Understanding** | Processes query and context token-by-token alongside generation. | Processes the entire input first, fully digesting the context before generation. |
| **Model Structure** | A single unified model block (simple architecture). | Separate encoder and decoder networks (two-stage process). |
| **Structure Control** | Relies on prompt template layout and instructions. | Highly steerable; the encoder map guides the decoder structure. |
| **Use-Case Fit** | General chat, open-ended reasoning, quick prototypes. | Multi-document summarization, translation, structured form output. |
| **Key Examples** | GPT-4, Gemini, Claude, Llama-3 | BART, T5, FLAN-T5, Pegasus |
