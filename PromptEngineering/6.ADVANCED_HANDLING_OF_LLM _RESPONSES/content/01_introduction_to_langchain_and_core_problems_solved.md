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

tr:nth-child(even) td{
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
    stroke: #388bfd !important;
    fill: #161b22 !important;
    rx: 6px;
    ry: 6px;
}
.mermaid text.actor,
.mermaid text.actor > tspan {
    fill: #e6edf3 !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .actor-line {
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}
.mermaid .messageLine0,
.mermaid .messageLine1 {
    stroke: #8b949e !important;
    stroke-width: 1.5px !important;
}
.mermaid .messageText {
    fill: #e6edf3 !important;
    stroke: none !important;
}
.mermaid #arrowhead,
.mermaid #crosshead,
.mermaid #filled-head {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}
.mermaid .sequenceNumber {
    fill: #ffffff !important;
    font-weight: 700 !important;
}
.mermaid .note {
    fill: #161b22 !important;
    stroke: #388bfd !important;
    stroke-width: 1.2px !important;
}
.mermaid .noteText,
.mermaid .noteText > tspan {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .labelBox {
    fill: #161b22 !important;
    stroke: #58a6ff !important;
}
.mermaid .labelText,
.mermaid .labelText > tspan {
    fill: #58a6ff !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .loopText,
.mermaid .loopText > tspan {
    fill: #79c0ff !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .loopLine {
    stroke: #58a6ff !important;
    stroke-width: 1.5px !important;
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
# Module 1: Introduction to LangChain & Core Problems Solved

### Objective
By the end of this module, you will be able to:
- Understand the limitations of raw LLM output and the need for structured frameworks in production-grade applications.
- Identify the five core engineering challenges that LangChain solves.

---

### Introduction: Why Raw APIs Fall Short

In basic LLM setups, interaction follows a simple loop: write a prompt, send it to the API (e.g., Gemini or OpenAI), and print the text response. This is sufficient for experiments but insufficient for production-grade applications.

If you want to build an actual AI assistant, a chatbot with memory, a system that can analyze hundreds of resumes in parallel, or an engine that dynamically pulls answers from local PDF documents, you need a framework. 

Just as web developers do not build large-scale websites using raw HTML files without frameworks like Flask, Django, or React, GenAI developers do not build production apps with raw prompts and basic API calls.

This is where **LangChain** comes in—a Python framework built to help you go from prompt to product.

---

### What is LangChain?

Imagine you are building an AI-powered HR assistant that needs to:
1. Read and summarize hundreds of resumes.
2. Match each candidate to the best job role.
3. Remember previous candidate details in a conversation.
4. Answer HR policy queries using company policy PDFs.

If you write this in raw Python using direct LLM API calls, you will quickly face several challenges:
- How do you manage prompts dynamically?
- How do you preserve memory and context across turns?
- How do you connect the LLM to external tools (search engines, calculators, databases)?
- How do you scale execution to handle multiple inputs in parallel?

LangChain provides modular, ready-to-use building blocks to manage these exact challenges, enabling you to build workflows like chatbots, document analyzers, and autonomous agents.

---

### Five Core Problems Solved by LangChain

#### Problem 1: Chaining Multiple LLM Steps
Suppose you want to execute a multi-step pipeline:
*   **Step 1:** Extract a job title from a resume.
*   **Step 2:** Summarize the candidate's experience.
*   **Step 3:** Recommend a matching job role based on the summary.

Doing this manually in Python becomes tedious when step requirements change dynamically, steps need to be reordered, or you need to chain 4–5 steps together with robust error handling.

*   **How LangChain Helps:** LangChain introduces **Chains** (such as `LLMChain` or LangChain Expression Language - LCEL pipelines) which let you create modular, reusable pipelines where data is passed seamlessly from one step to the next.
*   **Use Case:** Automated candidate screening systems that extract, score, and match profiles sequentially.

#### Problem 2: Maintaining Memory & Context
In a standard chatbot session:
*   **User:** *"Who is Elon Musk?"*
*   **LLM:** *"He is the CEO of Tesla and SpaceX..."*
*   **User:** *"Where was he born?"*

Because LLM APIs are stateless, the second query will fail to answer who "he" is unless the developer manually saves chat history and stitches the context back together for every prompt.

*   **How LangChain Helps:** LangChain provides built-in memory modules (like `ConversationBufferMemory` or `ConversationSummaryMemory`) that automatically manage chat history, optimize token limits, and construct the prompt context.
*   **Use Case:** Support chatbots that maintain thread context over long user sessions.

#### Problem 3: Using External Tools
Suppose a user asks a financial chatbot:
> *"According to the new tax regime, how much tax would be deducted if my salary is ₹10 lakhs?"*

To answer this, the chatbot must:
1. Lookup the latest tax slabs (which change annually and post-date the LLM's training cutoff).
2. Perform precise mathematical calculations across tax brackets.

LLMs lack real-time internet access by default and are notorious for making mathematical errors on multi-slab calculations. In raw Python, writing custom APIs to fetch data, parse government websites, execute math scripts, and compile the final text is highly complex.

*   **How LangChain Helps:** LangChain gives the model access to **Tools** (like search APIs, calculators, and custom Python functions). The framework enables the model to decide *when* to call a tool, *how* to parse the tool's output, and *how* to compile the final response.
*   **Use Case:** Financial calculators or live-data lookup bots.

#### Problem 4: Document Q&A (Retrieval Augmented Generation - RAG)
Suppose you have local PDFs (e.g., employee handbooks, policy guides) and want an AI to answer questions like *"What is our refund policy?"* or *"How many leaves can I take annually?"*

If you build this manually:
- You must write code to parse PDFs, web pages, and spreadsheets.
- You must chunk the text and write a search system to find the exact paragraphs relevant to the user's query.
- You must format and inject those paragraphs into the LLM prompt.

*   **How LangChain Helps:** LangChain provides ready-made document loaders, text splitters, vector store integrations, and retrieval chains. It handles PDF parsing, semantic search, context injection, and response generation in a few lines of code.
*   **Use Case:** Enterprise knowledge bases and internal HR policy search engines.

#### Problem 5: Batch, Streaming, and Async Workflows
If you need to:
- Generate summaries for 100 customer support tickets in a single execution.
- Show response text to users letter-by-letter (like ChatGPT) to minimize perceived latency.
- Handle thousands of concurrent user queries.

Writing raw asynchronous threads, chunk-processing routines, and token-streaming listeners in basic Python is error-prone and adds significant boilerplate.

*   **How LangChain Helps:** Every LangChain component implements the Runnable interface, exposing unified methods:
    *   `.batch()` and `.abatch()` for synchronous/asynchronous batch processing.
    *   `.stream()` and `.astream()` for synchronous/asynchronous token streaming.
*   **Use Case:** High-performance, concurrent, real-time web dashboards and customer support tools.
