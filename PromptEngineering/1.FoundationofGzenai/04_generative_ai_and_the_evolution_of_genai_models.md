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
    text-decoration:none;*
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
# Session 1: Foundations of Generative AI
## Module 4: Generative AI & The Evolution of GenAI Models

### Objective
By the end of this module, you will be able to:
- Define **Generative AI (GenAI)** and explain how it differs from traditional analytical ML.
- Outline the six phases of GenAI history from the Turing Test to modern Foundation Models.
- Describe the impact of GANs, the Transformer architecture, and self-attention on AI history.

---

### What is Generative AI?

Traditional Machine Learning models are analytical: they take inputs and predict labels, categories, or numbers (e.g., classifying an email as spam or predicting house prices).

**Generative AI (GenAI)** is a branch of AI that focuses on creating **new content** (text, images, code, audio, or video) from scratch. It learns the underlying probability distribution of its training data and generates novel samples that resemble the training examples.

*   *Example:* If you type: *"Write a poem about a rainy evening in Mumbai,"* the model synthesizes a unique, context-aware poem rather than searching a database of pre-written poems.

---

### The Evolution of Generative AI

The creative power of modern AI is the result of seven decades of research, moving from hardcoded rules to statistical predictions.

```text
[Phase 1: 1950s-70s] ➔ [Phase 2: 1980s-90s] ➔ [Phase 3: 2000s] ➔ [Phase 4: 2014-17] ➔ [Phase 5: 2017-19] ➔ [Phase 6: 2020-Now]
   Turing & ELIZA       Stochastic Nets         RNN Memory        GAN Creativity        Transformers         Foundations
```

---

#### Phase 1: Philosophy to Pattern (1950s–1970s)
*   **The Turing Test (1950):** Alan Turing posed the question: *"Can machines think?"* He proposed that if a machine's text conversations are indistinguishable from a human's, it exhibits intelligence.
*   **ELIZA (1966):** Developed at MIT, ELIZA simulated a psychotherapist. It did not "understand" anything; it used simple string replacement rules to reflect the user's inputs (e.g., User: *"My mother is mad."* ➔ ELIZA: *"Tell me more about your mother."*).
*   **Markov Chains (1970s):** Introduced statistical probability into language, predicting the next word based solely on the current word's probability.

---

#### Phase 2: Learning to Represent (1980s–1990s)
*   **Neural Networks:** Computational models modeled on human brain structures began processing digit recognition and basic classification.
*   **Boltzmann Machines (1985):** Developed by Geoffrey Hinton, these stochastic neural networks learned probability distributions from data, enabling models to generate variations of data rather than hardcoded outputs.

---

#### Phase 3: Structure and Sequence (2000s)
*   **Latent Dirichlet Allocation (LDA):** Allowed models to automatically group documents by hidden topics.
*   **Recurrent Neural Networks (RNNs):** Introduced sequence memory. RNNs processed words sequentially, allowing the model to remember preceding words when generating the next one.
    *   *The Bottleneck:* RNNs suffered from gradient issues, causing them to forget context over long sentences.

---

#### Phase 4: The Creative Explosion (2014–2017)
*   **Autoencoders:** Learned to compress high-dimensional data (like images) into a small code vector, and reconstruct it, laying the groundwork for latent representations.
*   **Generative Adversarial Networks (GANs - 2014):** Ian Goodfellow proposed a two-network competition:
    - **The Generator:** Creates fake data (e.g., synthetic faces).
    - **The Discriminator:** Evaluates if the data is real or fake.
    - As they compete, the generator becomes capable of producing highly realistic images and deepfakes.

---

#### Phase 5: The Transformer Revolution (2017–2019)
*   **The Transformer ("Attention is All You Need" - 2017):** Google researchers introduced self-attention. Instead of reading words one-by-one (like RNNs), Transformers process entire text sequences in parallel, capturing long-range context and semantic relations.
*   **BERT (2018):** Google's bidirectional transformer model, which reads text both left-to-right and right-to-left to understand context and intent.

---

#### Phase 6: The Era of Foundation Models (2020–Present)
*   **GPT-3 (2020):** A massive pre-trained model (175 billion parameters) capable of writing essays, code, and translation without task-specific training.
*   **Multimodal Integration (2021–Present):** Models like DALL-E (text-to-image) and CLIP mapped visual and textual data.
*   **ChatGPT, Gemini, Claude (2022–Present):** Aligned, conversational, multimodal models capable of coding, planning, tool usage, and real-time reasoning.
