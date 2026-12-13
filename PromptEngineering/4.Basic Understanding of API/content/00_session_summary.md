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
    margin:25px 0;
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

# Session 4: Basic Understanding of APIs (Master Guide)

Welcome to the restructured and reformatted guide for **Session 4: Basic Understanding of APIs**.

To facilitate learning, revision, and reference, this session has been split into **5 structured submodules**. Each submodule has been formatted as clean, standard Markdown.

---

## Session Objectives

By the end of this session, you will be able to:
- Understand how requests are routed and connections are established across the web.
- Explain the role of clients and servers in web architectures.
- Define what an API is and describe its purpose.
- Differentiate between dedicated serverful architectures and event-driven serverless platforms.
- Understand the HTTP protocol, construct structured JSON payloads, and utilize HTTP methods and status codes.

---

## Submodule Navigation Index

### 📂 [Module 1: How the Web Works: The Lifecycle of a Web Request](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/01_how_the_web_works.md)
*   **Concepts covered:** DNS resolution; TCP three-way handshake (SYN, SYN-ACK, ACK); **TLS/SSL & mTLS cryptographic handshakes**; encrypted data packets (header vs. payload); IP vs. MAC addresses; sequence diagram; and **Transport Security (TLS/mTLS) vs. Application Security (JWS/JWE)**.
*   **Key focus:** The complete 6-step lifecycle of an encrypted HTTPS web request from DNS lookup to connection termination.

### 📂 [Module 2: Client-Server Architecture & API Fundamentals](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/02_client_server_architecture_and_api_fundamentals.md)
*   **Concepts covered:** The request-response cycle; role separation between local devices and remote servers; the restaurant dining analogy; and APIs as abstraction layers.
*   **Key focus:** Communicating with remote servers without having to understand their internal algorithms.

### 📂 [Module 3: Backend Architectures: Serverful vs. Serverless APIs](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/03_serverful_vs_serverless_apis.md)
*   **Concepts covered:** Dedicated VMs (FastAPI/Llama deploys) vs. on-demand event-driven containers (Gemini API calls); billing models (hourly vs. active milliseconds/tokens); and scalability behaviors.
*   **Key focus:** Analyzing trade-offs like cold starts, infrastructure overhead, and cost optimization.

### 📂 [Module 4: HTTP Protocol, JSON, & Visualizing Real APIs](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/04_http_protocol_json_and_visualizing_real_apis.md)
*   **Concepts covered:** Data exchange language; key-value JSON parsing; standardizing communications via HTTP; and the medical clipboard form analogy.
*   **Hands-on:** Direct query to a live endpoint (`jsonplaceholder.typicode.com/users/1`) to inspect a real JSON payload.

### 📂 [Module 5: HTTP Methods & Status Codes](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/05_http_methods_and_status_codes.md)
*   **Concepts covered:** Action verbs (GET, POST, PUT, PATCH, DELETE); why LLM models require POST requests; and reading HTTP status code classes (1xx, 2xx, 3xx, 4xx, 5xx) to debug API errors.
*   **Key focus:** Troubleshooting common issues like 401 (auth keys) and 429 (rate limits).
