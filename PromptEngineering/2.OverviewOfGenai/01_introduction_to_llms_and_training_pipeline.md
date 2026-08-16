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
# Module 1: Introduction to LLMs & The Training Pipeline

### Objective
By the end of this module, you will be able to:
- Explain what Large Language Models (LLMs) are using the predictive text analogy.
- Detail the three stages of building an LLM: Generative Pre-training, Supervised Fine-Tuning, and Reinforcement Learning with Human Feedback (RLHF).
- Describe the purpose of tokenization, loss functions, optimizers, and reward models in LLM training.

---

### What is a Large Language Model (LLM)?

Think of the predictive text feature on your smartphone. When you start typing, it guesses the next word based on your personal texting history. It is highly convenient but limited in vocabulary, context length, and correctness.

Now, imagine a predictive system that has read nearly all publicly available digital text—Wikipedia, news reports, digitized books, scientific papers, forums, code repositories, and product reviews.

That is a **Large Language Model (LLM)**. Having parsed billions of text sequences, it does not just predict the next word; it predicts sentences, paragraphs, code blocks, and entire narratives, mimicking human tone, context, and reasoning.

---

### The LLM Training Pipeline

An LLM is trained in three progressive stages, similar to how a student goes from reading books to solving exam problems under a teacher's supervision.

```text
[Stage 1: Generative Pre-training] ➔ [Stage 2: Supervised Fine-Tuning] ➔ [Stage 3: RLHF]
         Base Model                        Instruction Model              Aligned Safety Model
```

---

### Stage 1: Generative Pre-training (Building Raw Intelligence)

The goal of this stage is to build a **Base Model** that understands grammar, vocabulary, facts, and structure.

#### 1. Data Collection & Cleaning
Researchers collect hundreds of billions of words from books, academic papers, and websites. Because raw internet scrape is noisy (spam, duplicate ads, broken characters, template headers), they clean it using automated filtering pipelines to normalize formatting, remove duplicates, and filter boilerplate text.

#### 2. Tokenization
Machine learning networks only process numbers, not text.
- **Tokenization** splits raw text into smaller chunks called **tokens** (which can be whole words, subwords, or punctuation characters).
- Each token is mapped to a unique numerical ID.

#### 3. Next-Token Prediction Training
Using the **Transformer architecture**, the model reads a string of tokens and tries to predict the very next token. If the model predicts incorrectly, it adjusts its internal settings.
- *What it learns:* Statistical probabilities. If the input is *"The iPhone battery life..."*, it learns that words like *"lasts"* or *"drains"* are highly probable next tokens, while *"potato"* is extremely low.
- *Output:* A **Base Model**. It can complete sentences, write poetry, or summarize paragraphs, but it cannot answer questions directly or follow chat instructions politely.

---

### Stage 2: Supervised Fine-Tuning (SFT) (Teaching Instruction Following)

The goal of SFT is to transition the Base Model into an **Instruction Model** that behaves like a helpful conversational assistant.

#### 1. Curating Prompt-Response Datasets
Instead of raw text, researchers feed the model a high-quality, labeled dataset of **Prompt-Response pairs** written by human annotators.
- *Prompt:* *"Translate to Hindi: Climate change"*
- *Response:* *"जलवायु परिवर्तन"*
- *Prompt:* *"Summarize the quarterly report..."*
- *Response:* *"Company revenue rose by 15% in Q4."*

#### 2. Loss Optimization Loop
During SFT, the model's predictions are compared to the correct human-annotated answers.
- **Loss Function:** Computes the mathematical difference (error) between the model's output and the target answer. This error can be represented mathematically as:
  $$\text{Loss} = \mathcal{L}(\hat{y}, y)$$
  where $\hat{y}$ is the model's output sequence prediction and $y$ is the ground-truth sequence written by human annotators.
- **Optimizer:** Adjusts the model's internal neural network weights to minimize the loss in the next training cycle.
- *Output:* An **Instruction-Following Model** that understands formatting instructions, lists, tone constraints, and question-answering guidelines.

---

### Stage 3: Reinforcement Learning with Human Feedback (RLHF) (Alignment & Safety)

While SFT models follow instructions, they lack judgment. They can hallucinate, output rude or robotic responses, or write harmful content if prompted maliciously. RLHF aligns the model with human values (helpfulness, honesty, and harmlessness).

#### 1. The Human Ranking Phase
Annotators are presented with a prompt and four different outputs generated by the SFT model. They rank the outputs from best (most helpful, polite, and safe) to worst.
- *Prompt:* *"Explain depression to someone going through it."*
  - *Output A:* A dry diagnostic definition from DSM-5.
  - *Output B:* *"You're not alone. Seeking help is okay."*
  - Humans rank Output B higher because it shows empathy.

#### 2. Training the Reward Model
These human preference rankings are used to train a separate, smaller neural network called the **Reward Model**. Its job is to ingest an LLM output and calculate a score predicting how much a human would approve of it.

#### 3. Reinforcement Learning via PPO
The main LLM is placed in a reinforcement loop:
- The LLM generates a response to a prompt.
- The Reward Model scores the response.
- **High score** ➔ positive update (reinforces this reasoning path).
- **Low score** ➔ negative update (penalizes this reasoning path).

This optimization is typically done using **Proximal Policy Optimization (PPO)**.
- *Output:* An **Aligned Model** (like ChatGPT or Gemini) that behaves politely, refuses unsafe prompts, and structures output in human-preferred formats.
