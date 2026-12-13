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
## Module 5: Production Best Practices: Error Handling, Security & Monitoring

### Objective
By the end of this module, you will be able to:
- Handle API rate limits and build an **exponential backoff** retry algorithm.
- Identify common HTTP status codes returned by LLM servers.
- Secure API keys and user inputs against injection attacks.
- Establish logging and monitoring to track costs, error rates, and latency.

---

### Designing for Production Reliability

Running LLM calls in production introduces challenges beyond prompt optimization. You must ensure your system remains stable when model servers fail, secure when users input malicious prompts, and observable when latency spikes.

---

### 1. Avoiding Unnecessary and Repeated API Calls

When users spam your application, or your code executes in a loop, redundant requests increase costs and latency.
*   **Caching:** Store responses to static or repetitive questions (e.g., *"What is the capital of France?"*) in a cache layer (like Redis or in-memory) to bypass the LLM.
*   **Rate Limiting:** Set limits on how many requests a user can make per minute or hour. This protects your API key from being drained by loops or abusive users and prevents the server from returning `429 Too Many Requests` errors.

---

### 2. Handling API Server Failures and Crashes

LLM APIs can experience outages or latency spikes under heavy load. If the API fails and your code has no error handling, the application will crash.

#### Common HTTP Status Codes
*   **400 Bad Request:** The request payload was invalid or malformed.
*   **401 Unauthorized:** The API key is missing, invalid, or expired.
*   **429 Too Many Requests:** You exceeded your rate limit or token quota.
*   **500/503 Internal Server/Service Unavailable:** The model provider's server is down or overloaded.

#### Retry with Exponential Backoff
Instead of retrying immediately (which can worsen server overload and run up API request counts), wait a progressively longer duration between each successive attempt.

```text
Failed Call ➔ [Wait 1s] ➔ Retry 1 ➔ Fail ➔ [Wait 2s] ➔ Retry 2 ➔ Fail ➔ [Wait 4s] ➔ Retry 3 ➔ Fail ➔ Exit/Error
```

Implementing this delay loop helps requests resolve once temporary server overloads subside.

---

### 3. API and Data Security

#### Input Validation and Sanitization
User inputs must be checked and cleaned before being sent to the LLM. Malicious users can use **prompt injection** to hijack the model's instructions (e.g. telling the model to ignore previous rules and output proprietary data). Reject or strip out scripts, system command structures, and unsupported characters.

#### Secret Key Security
- **Never Hardcode Keys:** Use environment variables and `.env` files locally.
- **Production Secrets Managers:** In staging and production environments, retrieve keys from dedicated secret managers (e.g. AWS Secrets Manager, Google Cloud Secret Manager, or HashiCorp Vault) rather than storing them in plain text configuration files.

#### Privacy and Compliance
If your application processes personally identifiable information (PII) like names, emails, medical history, or credit cards, ensure your pipeline complies with relevant data protection regulations (e.g., GDPR, HIPAA). Configure your LLM provider agreements to prevent them from training their models on your API inputs.

---

### 4. Logging & Monitoring (Observability)

You cannot optimize what you do not measure. Once your application is live, you must track its behavior.

#### Logging (App Memory)
Keep structured logs of individual requests:
- Request timestamp.
- Input prompt length and output text.
- Token count consumed (input vs. output).
- Response status code and error messages.
- User feedback (if collected).

#### Monitoring (App Health)
Visualize overall metrics in a dashboard to track:
- **Total Request Volume:** Daily/hourly query counts.
- **Latency:** Average response time in milliseconds.
- **Error Rates:** Percentage of failed API calls.
- **Token Consumption:** Cumulative billing charges.
