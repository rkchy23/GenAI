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
    text-decoration:none;
}

a:hover{
    text-decoration:underline;
}

/* ===========================================
   IMAGES
=========================================== */

img{
    max-width:100%;
    display:block;
    margin:auto;
    border-radius:10px;
    box-shadow:0 0 20px rgba(0,0,0,.3);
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
   INTERVIEW QUESTIONS
=========================================== */

.interview{
    background:#1d2935;
    border-left:6px solid #58a6ff;
    padding:20px;
    border-radius:8px;
}

/* ===========================================
   KEY TAKEAWAYS
=========================================== */

.takeaway{
    background:#0f3d2e;
    border-left:6px solid #3fb950;
    padding:20px;
    border-radius:10px;
}

/* ===========================================
   TIP BOX
=========================================== */

.tip{
    background:#13233c;
    border-left:6px solid #58a6ff;
    padding:18px;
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
</style>
# Session 5: API Integration with LLMs (Master Guide)

Welcome to the restructured and reformatted guide for **Session 5: API Integration with LLMs**.

To facilitate learning, revision, and reference, this session has been split into **5 structured submodules**. Each submodule is cleaned of page-break noise, contains normalized formatting, features clean code blocks, and uses markdown lists instead of raw symbols.

---

## Session Objectives

By the end of this session, you will be able to:
- Explain what Black Box LLMs are and why providers restrict internal visibility.
- Understand the role of APIs in programmatic LLM access.
- Generate and manage API keys securely using `.env` files and `.gitignore`.
- Explain how tokens work and analyze the cost metrics of API interactions.
- Apply cost-saving techniques, including precise prompts, tiered model routing, caching, and output limits.
- Design production-ready systems using exponential backoff, input sanitization, and observability dashboards (logging/monitoring).

---

## Submodule Navigation Index

### 📂 [Module 1: Introduction to Black Box LLMs & The Role of APIs](file:///C:/Rajesh/Aprompt%20Engineering/5.API%20Integration%20with%20LLM/1.md)
*   **Concepts covered:** Shifting from prompts to code; the restaurant waiter analogy; characteristics of Black Box models; intellectual property; infrastructure; and abstraction.
*   **Key focus:** Why APIs are essential for large-scale foundation models.

### 📂 [Module 2: Authentication, API Keys & Security](file:///C:/Rajesh/Aprompt%20Engineering/5.API%20Integration%20with%20LLM/2.md)
*   **Concepts covered:** Identity validation on servers; digital key card analogy; and step-by-step key generation on Google AI Studio.
*   **Key focus:** Key security protocols (preventing hardcoded secrets, using `.env` with `python-dotenv`, `.gitignore` setup, key scoping, and IP restrictions).

### 📂 [Module 3: Understanding Tokenization & Cost Dynamics](file:///C:/Rajesh/Aprompt%20Engineering/5.API%20Integration%20with%20LLM/3.md)
*   **Concepts covered:** Input vs. Output token charging formulas; subword tokenization (slicing words into parts); and punctuation/spacing tokens.
*   **Key focus:** Identifying factors that bloat token consumption in development.

### 📂 [Module 4: Cost Optimization Strategies](file:///C:/Rajesh/Aprompt%20Engineering/5.API%20Integration%20with%20LLM/4.md)
*   **Concepts covered:** Writing concise prompt structures (sentiment prompt case study showing a 69% token reduction); capping outputs with `max_tokens`; and preventing duplicate calls.
*   **Key focus:** Building a **Tiered Model Routing** pipeline (routing simple tasks to cheap models and reserving expensive models for escalations) and implementing **API Response Caching**.

### 📂 [Module 5: Production Best Practices: Error Handling, Security & Monitoring](file:///C:/Rajesh/Aprompt%20Engineering/5.API%20Integration%20with%20LLM/5.md)
*   **Concepts covered:** Handling rate limits; identifying HTTP error codes (400, 401, 429, 500); implementing **Exponential Backoff** retry loops; prompt injection sanitization; and data compliance (GDPR/HIPAA).
*   **Key focus:** Building observability pipelines (logging request inputs, completion text, latency, and error states).