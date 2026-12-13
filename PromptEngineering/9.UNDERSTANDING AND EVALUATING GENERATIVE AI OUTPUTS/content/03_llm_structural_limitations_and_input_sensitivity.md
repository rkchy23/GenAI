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

# Module 3: LLM Structural Limitations & Input Sensitivity

When evaluating AI systems, we need to go beyond simply spotting wrong answers. We must act like detectives and trace the failure back to its source. 

Is the model's knowledge out of date? Did it lose information in the middle of a long prompt? Was it even capable of accessing the required information? 

Understanding the structural constraints and input sensitivities of Large Language Models (LLMs) allows us to design better tests, interpret output quality, and write robust prompts.

---

## 1. Structural Limitations

No matter how advanced an LLM is, it is fundamentally shaped by the data and architecture on which it was trained. These structural limitations impact output quality in predictable ways.

### Limitation 1: Stale Knowledge (Knowledge Cutoff)
* **What it is**: Base LLMs are trained on static datasets up to a specific cutoff date. After that point, they do not "know" how the world has changed.
* **Real-World Impact**:
  * **Tax regime example**: If a user asks, *"What will my salary deduction be under the new tax regime if my salary is 10 LPA?"*, a base model whose training cutoff was before the tax policy update might compute an incorrect figure based on the old tax regime, having no clue about the changes.
  * **Compliance and Finance**: A compliance bot might cite a law that was recently amended, or a financial tool might analyze stock trends while missing the last quarter's earnings.
* **Takeaway**: Outdated responses are not always hallucinations; they are often the result of expired static knowledge.

### Limitation 2: No Real-Time Sensing
* **What it is**: Base models do not have active eyes or ears. They cannot browse the web, check APIs, query databases, or read system sensors unless we explicitly wire them to external tools.
* **Real-World Impact**:
  * **Weather example**: If you ask a base model, *"What's the weather in Mumbai right now?"*, it cannot tell you. It might say, *"Mumbai typically has a humid climate..."* or guess based on historic averages.
* **Evaluation best practice**: When benchmarking models for tasks requiring live data, check if the system successfully triggers the external tool (e.g., a weather API) rather than guessing. Penalize models that make up specific facts when they do not have live access.

### Limitation 3: Context Window Boundaries
* **What it is**: Every LLM has a strict limit on the number of tokens (words, characters, and formatting symbols) it can process at one time. If you exceed this context window, the model will either throw an error or start dropping earlier parts of the input.
* **Real-World Impact**:
  * **Lost in the middle**: In long inputs (like a 120-page document), models often suffer from degraded reasoning and might miss key clauses buried in the middle or early pages.
  * **Chat memory loss**: In a customer support session, the model might forget troubleshooting steps discussed at the beginning of the conversation.

---

## 2. Input Sensitivity

Even if a model has fresh knowledge, access to tools, and plenty of space in its context window, you can still get wildly different outputs just by asking the question a slightly different way. 

Language models are non-deterministic, probability-based systems. This makes them highly sensitive to small shifts in how inputs are phrased, ordered, or layered.

```mermaid
graph TD
    A[Input Sensitivity] --> B[Prompt Phrasing Effects]
    A --> C[Order Effects in Few-Shot Prompts]
    A --> D[Instruction Hierarchy Conflicts]
    
    B --> B1["Minor wording changes alter tone, length, or facts"]
    C --> C1["The last example in a list dominates model behavior"]
    D --> D1["Conflict between System Prompts, User Inputs, and Tool Templates"]
```

### 1. Prompt Phrasing Effects
Minor wording tweaks can lead to major shifts in tone, length, and detail.
* **Example**:
  * *Prompt A*: `"Tell me about World War II."` (Invites general, narrative-heavy storytelling).
  * *Prompt B*: `"List three key political events from World War II in bullet points."` (Demands structured, concise precision).
* **Takeaway**: If you do not control for phrasing in your test cases, you might misjudge a model's true capability.

### 2. Order Effects in Few-Shot Prompts
When using few-shot prompting (giving the model examples of correct behavior before asking a new question), the order of those examples matters. LLMs learn patterns from what they just read, and the most recent example (the one placed right before the final question) often dominates the model's behavior.
* **Example**: If you train a customer support bot with three prior examples—one empathetic, one factual, and one humorous—and the humorous one is last, the bot is much more likely to generate a humorous response to the user's query, even if it is inappropriate for a serious complaint.
* **Takeaway**: Example order can shift the level of detail, response structure, and what information the model prioritizes first.

### 3. Instruction Hierarchy Conflicts
Modern AI systems build prompts using multiple layers:
1. **System Prompt**: Set by the developer (e.g., *"Be helpful and concise."*).
2. **User Input**: Entered by the user (e.g., *"Give me a detailed, page-long explanation."*).
3. **Tool Wrapper**: Programmatically appended (e.g., *"Respond in Markdown only."*).

When these layers request conflicting things, the model must choose which instructions to prioritize.
* **Example**: If a developer's system prompt dictates extreme brevity, but the user explicitly asks for a detailed, step-by-step tutorial, the model might produce a short, unhelpful summary because the system instruction took precedence.
* **Takeaway**: Conflicting instruction layers lead to inconsistent behavior and make evaluations difficult if the prompt stack is not fully transparent.
