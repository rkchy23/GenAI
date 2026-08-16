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
# Session 1: Foundations of Generative AI (Master Guide)

Welcome to the restructured and reformatted guide for **Session 1: Foundations of Generative AI**.

To facilitate learning, revision, and reference, this session has been split into **5 structured submodules**. Each submodule is cleaned of page-break noise and formatting issues, features standardized layout design, and uses clean markdown formatting.

---

## Session Objectives

By the end of this session, you will be able to:
- Understand the differences and connections between AI, Machine Learning (ML), and Deep Learning (DL).
- Map the steps of the Machine Learning Lifecycle.
- Differentiate between supervised regression/classification, unsupervised clustering/dimensionality reduction, and reinforcement learning.
- Outline the deep learning backpropagation loop.
- Describe the 70-year history of generative AI development, from the Turing Test to modern Foundation Models.
- Understand generation hyperparameters (temperature, Top-K, Top-P) and navigate Hugging Face resources.

---

## Submodule Navigation Index

### 📂 [Module 1: Introduction to AI, Machine Learning & The ML Lifecycle](01_introduction_to_ai_machine_learning_and_the_ml_lifecycle.md)
*   **Concepts covered:** What is AI?; rule-based logic vs. adaptive learning; industry applications (healthcare Watson, Tesla Autopilot, fraud detection); and the 7-step ML lifecycle (collect, prepare, choose, train, evaluate, tune, predict).
*   **Key focus:** Understanding the baseline cycle of machine intelligence.

### 📂 [Module 2: The Three Types of Machine Learning](02_the_three_types_of_machine_learning.md)
*   **Concepts covered:** Supervised learning (Regression vs. Classification); Unsupervised learning (Clustering vs. Dimensionality Reduction); and Reinforcement Learning (Model-based vs. Model-free).
*   **Key focus:** Categorizing algorithms based on how they digest datasets and environment rewards.

### 📂 [Module 3: Deep Learning & Artificial Neural Networks](03_deep_learning_and_artificial_neural_networks.md)
*   **Concepts covered:** Neural network nodes (Input, Hidden, Output layers); feedforward transformations; loss calculations; backpropagation error redistribution; and optimization.
*   **Key focus:** The nested hierarchy of AI ➔ ML ➔ DL.

### 📂 [Module 4: Generative AI & The Evolution of GenAI Models](04_generative_ai_and_the_evolution_of_genai_models.md)
*   **Concepts covered:** What is GenAI?; analytical vs. generative models; and the 6 historical phases (Turing Test, ELIZA, Boltzmann Machines, RNNs, GANs, Transformers, and Foundation Models).
*   **Key focus:** Trace the technological shifts that led from simple script mirroring to content synthesis.

### 📂 [Module 5: GenAI Hyperparameters, Hugging Face & Ethical Trade-offs](05_genai_hyperparameters_hugging_face_and_ethical_trade_offs.md)
*   **Concepts covered:** Temperature risk dial; Top-K candidate thresholds; Top-P nucleus probabilities; Hugging Face Hub (libraries, spaces, chat); and benefits/challenges (productivity, bias, copyright, deepfakes).
*   **Key focus:** Fine-tuning generation randomness and navigating open-source codebases.
