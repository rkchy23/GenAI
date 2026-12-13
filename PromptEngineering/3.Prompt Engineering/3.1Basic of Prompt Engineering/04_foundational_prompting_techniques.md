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
# Module 4: Foundational Prompting Techniques

## Objective
By the end of this module, you will be able to:
- Define and implement the four foundational prompting techniques: **Zero-Shot**, **One-Shot**, **Few-Shot**, and **Role-Based** prompting.
- Identify the advantages and limitations of each technique.
- Compare and contrast Few-Shot (example-driven) and Role-Based (persona-driven) prompting.

---

## The Prompting Spectrum

The amount of context or guidance you provide in a prompt determines how accurately the model executes your task. This ranges from providing no examples to demonstrating complex patterns.

---

## 1. Zero-Shot Prompting (No Examples)
You ask the model to perform a task relying solely on its pre-trained knowledge, without providing any examples.

*   **Analogy:** Telling a new customer support employee: *"Reply to this customer email,"* without showing them any template files or past ticket logs.
*   **Example Prompt:**
    ```text
    Translate this sentence to French: 'The weather is nice today.'
    ```
*   **Pros:** Quick, simple, and highly flexible for standard or general tasks.
*   **Cons:** Unpredictable on highly specialized tasks or custom structures.

---

## 2. One-Shot Prompting (One Example)
You provide the model with exactly one example input-output pair before asking it to solve a new query.

*   **Analogy:** Showing a student a single completed thank-you note before asking them to write their own.
*   **Example Prompt:**
    ```text
    Convert the sentence to passive voice.

    Input: 'The chef cooked the meal.'
    Output: 'The meal was cooked by the chef.'

    Input: 'The teacher praised the student.'
    Output:
    ```
*   **Pros:** Rapidly shows the model the required formatting or syntax without flooding context.
*   **Cons:** One example might not provide enough context for complex logical reasoning or edge cases.

---

## 3. Few-Shot Prompting (Multiple Examples)
You include multiple (typically 2 to 5) input-output examples in your prompt before appending the final query.

*   **Analogy:** Giving a copywriter 3 or 4 sample Instagram captions to show the desired style, hashtag frequency, and tone before they write a new post.
*   **Example Prompt:**
    ```text
    Translate the English phrases to Spanish:

    1. Hello ➔ Hola
    2. Good morning ➔ Buenos días
    3. Thank you ➔ Gracias

    4. What time is it? ➔
    ```
*   **Pros:** Highly effective for teaching custom schemas, data extraction patterns, and complex classification structures.
*   **Cons:** Incurs higher input token costs and manual preparation time.

---

## 4. Role-Based Prompting (Persona Definition)
You assign the AI a specific persona, background, or job title (e.g., Recruiter, Attorney, Chef) to shape its tone and knowledge depth.

*   **Analogy:** If you ask a medical question:
    - A *Doctor* provides detailed medical terminology and clinical steps.
    - A *Teacher* explains using simple analogies and diagrams.
    - A *Parent* explains with comfort and basic care.
    - The role alters the communication style and depth.
*   **Example Prompt:**
    ```text
    You are a career counselor. Recommend job roles for a candidate with a mechanical engineering degree and strong communication skills.
    ```

---

## Comparison Matrix: Few-Shot vs. Role-Based

| Aspect | Few-Shot Prompting | Role-Based Prompting |
| :--- | :--- | :--- |
| **Core Method** | **Example-driven** (shows patterns). | **Persona-driven** (defines character). |
| **Purpose** | Teaches formatting, syntax, and structural patterns. | Adjusts vocabulary complexity, domain knowledge, and tone. |
| **Strengths** | Enforces consistent structure. | Adds depth and matches specific professional domains. |
| **Best For** | Data classification, translation, JSON schema generation. | Career advice, code reviews, email drafting, teaching. |
| **Limitations** | Performance relies on exemplar quality. | Model can sometimes produce rigid or overly stereotypical responses. |
| **Combination** | **Yes:** Combine them (e.g., *"You are a French teacher [Role]. Translate: Hello ➔ Bonjour [Few-Shot]"*). |
