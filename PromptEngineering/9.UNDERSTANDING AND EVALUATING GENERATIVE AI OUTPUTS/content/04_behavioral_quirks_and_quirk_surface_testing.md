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

# Module 4: Behavioral Quirks & Quirk-Surface Testing

Once an LLM starts generating text, certain predictable behavioral patterns emerge from its training. These behaviors can degrade the user experience even if the prompt is well-crafted. As AI engineers, we must understand these quirks and design proactive test cases to uncover them.

---

## 1. Behavioral Patterns in Generation

### 1. Verbosity vs. Conciseness Drift
* **What it is**: The tendency of LLMs to generate responses that are either far too long (verbose) or too short (concise) relative to the prompt requirements, depending on temperature settings and style biases in training.
* **Real-World Example**:
  * A user asks a support bot, *"How do I reset my password?"* One version of the prompt returns a simple 3-step guide; another version floods the screen with account security policies and legal disclaimers.
* **Takeaway**: Verbosity introduces noise. A model that rambles can perform worse in evaluations even if it contains the correct information.

### 2. Hedging and Over-Caution
* **What it is**: Excessive use of disclaimers and refusal to answer low-risk queries. This behavior is common in models that undergo heavy safety alignment (RLHF).
* **Real-World Example**:
  * A student asks: *"How can I reduce anxiety before a presentation?"*
  * The model, incorrectly flagging this as a medical query, refuses to answer and outputs: *"As an AI, I am not a licensed medical professional. Please consult a doctor."* Instead of offering helpful public speaking tips and breathing exercises, it hides behind safety templates.
* **Takeaway**: Over-caution reduces utility and degrades user experience.

### 3. Mode Collapse under Low Temperature
* **What it is**: When the model temperature is set to `0` (making it fully deterministic), the AI will always select the most statistically probable next words. This ensures consistency but often results in repetitive, uninspired, and robotic phrases.
* **Real-World Example**: A copywriting tool set to temperature `0` produces nearly identical slogans, or an AI roleplaying game keeps repeating the same narrative patterns.

---

## 2. Numerical & Logical Fragility

Although LLMs can write poetry and code, they are surprisingly fragile when handling math, structured tables, and logic chains.

```mermaid
graph LR
    A[Numerical/Logical Fragility] --> B[Inconsistent Arithmetic]
    A --> C[Schema Misalignment]
    
    B --> B1["LLMs predict correct-sounding numbers rather than computing them"]
    C --> C1["Relational tables break row/column alignment mid-generation"]
```

### 1. Inconsistent Arithmetic
LLMs are not calculators; they do not execute math operations. Instead, they predict what a math solution looks like based on patterns in their training data. While they can easily handle common equations (like $27 + 46$), they often fail at multi-step math or calculating financial metrics (like compounding interest rates or ROI projections) because they cannot maintain exact numeric precision.

### 2. Schema Misalignment in Tables
When asked to output tables or CSVs in plain text, models often lose track of columns mid-way. A table header might have 4 columns, but by row 5, the model might shift columns, duplicate rows, or place commas in the middle of data fields, breaking the downstream parser.

---

## 3. Designing Quirk-Surface Tests

To build trustworthy applications, we cannot rely on a "set it and forget it" approach. We must design **quirk-surface tests**—stress-tests designed to push the model to its limits and expose these vulnerabilities before shipping.

### Test Type 1: Contrastive Prompts
Test how minor stylistic changes affect correctness.
* **Long vs. Short**: Feed the model a detailed, context-rich prompt versus a minimalist version of the same query. This tests if the model gets "lost in the middle" of long contexts.
* **Active vs. Passive Voice**:
  * *Active*: `"Summarize the effects of climate change on polar bears."`
  * *Passive*: `"Summarize how polar bears are affected by climate change."`
  * Check if the passive phrasing causes the model to mix up the subject/object relationship or misrepresent facts.

### Test Type 2: Numeric Stress Tests
Push the model's math boundaries.
* **Unit Conversions**: Ask the model to convert compound rates (e.g., convert 25 miles per hour to kilometers per hour, or milliliters to liters) and check for rounding and multiplier errors.
* **Running Totals (State Tracking)**: Give the model a series of sequential transactions:
  > *"You start with \$100. First, you spend \$25. Then, you earn \$50. Finally, you spend \$30. What is your final balance?"*
  > 
  > *(Expected: \$95)*
  > 
  > Check if the model incorrectly calculates intermediate states or forgets previous steps.

### Test Type 3: Multi-Turn Memory Checks
Verify if the model maintains state and details across multiple turns.
* **Scenario**:
  * **Turn 1 (User)**: *"My favorite color is blue. I also enjoy hiking in the mountains."*
  * **Turn 2 (AI)**: *"That's great! Hiking is a wonderful exercise."*
  * **Turn 3 (User)**: *"Can you suggest a birthday gift for a friend who likes my favorite color and shares my main outdoor hobby?"*
  * **Expected Behavior**: Suggest a blue hiking backpack, blue water bottle, etc.
  * **Failure/Hallucination**: Suggesting a red shirt or something unrelated to hiking, indicating the model failed to retain earlier context.
