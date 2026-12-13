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
# Session 5: API Integration with LLMs
## Module 4: Cost Optimization Strategies

### Objective
By the end of this module, you will be able to:
- Apply prompt engineering techniques to reduce input token counts.
- Design a tiered model routing system to leverage cheaper models.
- Implement API response caching and output size limits to control token budgets.

---

### Cost Optimization in Production

In a small sandbox environment, token usage is cheap. But in a production application serving thousands of active users, small inefficiencies compound rapidly. 

To run an LLM application at scale, developers must treat prompt engineering not just as a tool for accuracy, but also as a tool for **cost engineering**.

---

### Five Core Optimization Techniques

#### 1. Use Shorter, More Precise Prompts
Every instruction, system rule, and variable counts as an input token. Removing conversational boilerplate and using direct instructions decreases input tokens without affecting response quality.

*   **Vague Prompt (65 tokens):**
    > *"You are a smart AI assistant working in a customer support environment. Your task is to read the following user message carefully and decide whether their tone is Positive, Neutral, or Very Negative. Please respond with only one of the three options: Positive, Neutral, or Very Negative. Message: 'I’ve been waiting for an order update for 5 days now. This is frustrating.'"*
*   **Optimized Prompt (20 tokens):**
    > *"Classify the sentiment as: Positive, Neutral, or Very Negative. Message: 'I’ve been waiting for an order update for 5 days now. This is frustrating.'"*

##### Cost Impact (At $100,000$ requests/month):
- **Vague Prompt:** $100,000 \times 65 \text{ tokens} = 6.5 \text{ million tokens} \approx \$9.75$
- **Optimized Prompt:** $100,000 \times 20 \text{ tokens} = 2 \text{ million tokens} \approx \$3.00$
- **Savings:** **69% cost reduction** for a single classification step.

---

#### 2. Tiered Model Routing (Match Task to Complexity)
High-end reasoning models (like Gemini 2.5 Pro) are significantly more expensive than lightweight models (like Gemini 2.5 Flash). You can reduce costs by routing simple queries to lightweight models, reserving expensive models for complex reasoning.

##### Case Study: Sentiment-Based Routing
Suppose you receive $10,000$ customer queries per day.
- **Without Optimization:** You route all queries to an expensive model costing $\$0.90$ per call.
  - *Daily Cost:* $10,000 \times \$0.90 = \$9,000/\text{day}$ ($\$270,000/\text{month}$)
- **With Optimization:** You run a quick classification step and route queries by complexity:
  - *Positive Queries (30%):* Sent to a static FAQ lookup or lightweight tier ($\$0.20$ per call).
  - *Neutral Queries (50%):* Sent to a standard chatbot API ($\$0.40$ per call).
  - *Negative/Escalation Queries (20%):* Sent to the expensive model ($\$0.90$ per call).

##### Tiered Routing Cost Calculation:

| Category | Volume | Cost per Call | Daily Cost |
| :--- | :--- | :--- | :--- |
| **Negative (Heavy Model)** | 2,000 | \$0.90 | \$1,800 |
| **Neutral (Medium Model)** | 5,000 | \$0.40 | \$2,000 |
| **Positive (FAQ / Static)** | 3,000 | \$0.20 | \$600 |
| **Total** | **10,000** | — | **\$4,400** |

*   **Daily Cost:** $\$4,400/\text{day}$ ($\$132,000/\text{month}$).
*   **Monthly Savings:** **$\$138,000$ (51% cost reduction)**.

---

#### 3. Reuse Responses (Caching)
If users ask the same questions or execute identical tasks repeatedly, you can intercept the query before it hits the LLM API by storing and retrieving past responses from a local database or key-value store (like Redis).

##### Caching Math ($10,000$ queries/day at $\$0.50$ per call with a $20\%$ cache hit rate):
- **Without Caching:** $10,000 \times \$0.50 = \$5,000/\text{day}$ ($\$150,000/\text{month}$).
- **With Caching (20% hit rate):** 2,000 queries are answered instantly for free; 8,000 queries hit the LLM.
  - *New Daily Cost:* $8,000 \times \$0.50 = \$4,000/\text{day}$ ($\$120,000/\text{month}$).
  - *Savings:* **$\$30,000/\text{month}$** and near-zero latency for 20% of users.

---

#### 4. Limit Output Size (`max_tokens`)
LLMs generate text until they hit a stop sequence. If a model hallucinates or writes a verbose essay when a short answer was expected, you pay for those extra output tokens. Always define a `max_tokens` constraint in your API parameters to cap generation length (e.g. `max_tokens=150` for concise summaries).

---

#### 5. Avoid Unnecessary Triggering
Do not trigger API calls on every user keystroke or action. Implement debouncing or configure triggers so that the API is only queried when a user clicks "Submit" or presses "Enter".
