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
## Module 5: GenAI Hyperparameters, Hugging Face & Ethical Trade-offs

### Objective
By the end of this module, you will be able to:
- Explain how **Temperature**, **Top-K**, and **Top-P** sampling control LLM generation randomness.
- Navigate the **Hugging Face** hub, accessing models, spaces, and HuggingChat.
- Analyze the benefits (productivity, personalization, synthetic data) and risks (bias, copyright, job displacement) of GenAI.

---

### GenAI Generation Hyperparameters (Controlling AI Randomness)

Large Language Models do not select words deterministically. Instead, they output a list of candidate words and calculate a probability score for each. Hyperparameters are the dials we use to control how the model selects the next word from this probability list.

---

### The Chef's Ingredient Choice Analogy

To understand how these parameters work together, imagine an AI chef deciding which ingredient to add next to a gourmet soup. 

The AI chef scans the kitchen and compiles a list of ingredients sorted by how likely they are to taste good in this specific soup:
1.  **Salt:** 70% probability
2.  **Pepper:** 15% probability
3.  **Parsley:** 10% probability
4.  **Lemon Juice:** 4.5% probability
5.  **Chocolate:** 0.5% probability

Here is how **Top-K**, **Top-P**, and **Temperature** control the chef's choice:

---

### 1. Top-K Sampling (Limiting the Search Pool Size)
Top-K restricts the model to choosing *only* from the **$K$ most probable words** at the top of the list. All other words are thrown out of consideration.

*   **How it works:** If you set $K = 3$, the chef is only allowed to look at the top 3 ingredients on the shelf: **[Salt, Pepper, Parsley]**. The remaining options (Lemon Juice, Chocolate) are ignored completely, even if the model is set to high creativity.
*   **Best Use Case:** Keeps the model focused and prevents it from selecting completely bizarre, low-probability words that would make the sentence incoherent.

---

### 2. Top-P Sampling (Nucleus Sampling / Dynamic Pool Size)
Instead of restricting the pool to a fixed number of words, Top-P limits the pool to a **cumulative probability threshold $P$**. The model looks down the list and adds words to the pool until their probabilities sum up to $P$ (e.g., $P = 0.95$ / 95%).

*   **How it works:** If you set $P = 0.95$ (95%):
    *   The chef adds **Salt** (70%). (Sum = 70%)
    *   The chef adds **Pepper** (15%). (Sum = 85%)
    *   The chef adds **Parsley** (10%). (Sum = 95%)
    *   *The threshold is reached.* The selection pool is locked as **[Salt, Pepper, Parsley]**. The chef ignores Lemon Juice and Chocolate because they fall outside the top 95% cumulative probability mass.
*   **Why it's dynamic:** If the model is highly confident (e.g., the prompt is *"Two plus two is..."* where *"four"* has a 99% probability), the Top-P pool shrinks to just that one word. If the model is in a creative task, the probabilities are spread out, and the selection pool expands dynamically to include 20 or 30 words.

---

### 3. Temperature (The Risk Dial / Creativity Control)
Once the selection pool is filtered (by Top-K or Top-P), **Temperature** dictates how the probabilities are scaled before the final choice is sampled. Think of Temperature as a dial controlling how "adventurous" the chef is.

```text
Low Temp (0.2)   ➔ Sharpen probabilities ➔ Always choose "Salt" (Safe & Predictable)
Mid Temp (0.7)   ➔ Balanced distribution ➔ Usually "Salt", occasionally "Pepper"
High Temp (1.2)  ➔ Flatten probabilities  ➔ Equal chance of "Salt", "Parsley", or "Lemon Juice" (Creative / Wild)
```

*   **Low Temperature (0.1 – 0.3):** *Predictable & Factual.* The model "sharpens" the distribution, making the top option (Salt) stand out even more. (Ideal for coding, math, and factual question answering).
*   **Balanced Temperature (0.5 – 0.7):** *Coherent & Professional.* Standard setting for general chat, summaries, and email drafting.
*   **High Temperature (0.8 – 1.0+):** *Creative & Random.* The model "flattens" the probabilities, making less likely options (like Lemon Juice) nearly as eligible as Salt. (Ideal for brainstorming, creative writing, and roleplaying).

---

### Summary Checklist: Which Dial to Turn?

| Goal | Temperature setting | Top-K setting | Top-P setting |
| :--- | :--- | :--- | :--- |
| **Solve a Math Equation** | **Low** (0.1 - 0.2) | **Low** (1 - 5) | **Low** (0.1 - 0.3) |
| **Draft a Business Email** | **Balanced** (0.5 - 0.7) | **Medium** (20 - 40) | **Balanced** (0.7 - 0.8) |
| **Brainstorm Fiction Plotlines** | **High** (0.9 - 1.2) | **High** (50 - 100) | **High** (0.9 - 0.95) |

---

### Introduction to Hugging Face

**Hugging Face** is the leading open-source platform and community repository for machine learning models, datasets, and demo applications.

*   **Pre-trained Models:** Access thousands of open-source models (like LLaMA, Mistral, Gemma) that can be downloaded and run locally.
*   **Transformers Library:** An open-source Python library that lets developers load and query AI models with a few lines of code.
*   **Hugging Face Spaces:** A hosting service for running web-based AI demos (using Gradio or Streamlit).
*   **HuggingChat:** A free browser-based chat interface to test top-tier open-source LLMs directly.
    *   *Link:* [HuggingFace Portal](https://huggingface.co/) | [HuggingChat](https://huggingface.co/chat/)

---

### Benefits and Challenges of GenAI

#### Benefits:
1.  **Productivity Optimization:** Automating repetitive administrative tasks (drafting email replies, summarizing transcripts, generating reports).
2.  **Creativity Acceleration:** Overcoming blank-page syndrome by using the AI to brainstorm alternative plotlines, design layouts, or copy variations.
3.  **Personalization at Scale:** Customizing learning curriculums, fitness schedules, or retail recommendations for millions of users individually.
4.  **Data Augmentation:** Creating high-quality synthetic datasets (e.g., mock medical patient histories) to train other machine learning models without violating privacy regulations.

#### Challenges & Risks:
1.  **Algorithmic Bias:** Training datasets scraped from the web contain human stereotypes. If uncorrected, models propagate biased profiles in hiring or lending tasks.
2.  **Plagiarism & Copyright:** Generative outputs can resemble protected artworks or text sequences, leading to legal liabilities.
3.  **Job Displacement:** Automation of junior-level writing, coding, and illustration tasks may impact entry-level employment markets.
4.  **Security Risks:** Bad actors using voice cloning and image generation to conduct targeted phishing attacks or create deepfakes of public figures.
