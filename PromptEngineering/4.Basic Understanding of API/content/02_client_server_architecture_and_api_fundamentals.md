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
# Module 2: Client-Server Architecture & API Fundamentals

## Objective
By the end of this module, you will be able to:
* Explain the concept of **Client-Server Architecture**.
* Define what an **API** (Application Programming Interface) is and explain its role as an abstraction layer.
* Map the restaurant waiter analogy to technical system operations.

---

## What is Client-Server Architecture?

The foundational model for modern web systems is the **Client-Server Architecture**. In this setup, tasks and workloads are split between a service requester (the client) and a service provider (the server).

```plaintext
[Client (Browser/App)]  ➔─── HTTP Request ───➔  [Server (Databases/Compute)]
                       Local Device             Remote Data Center
[Client (Browser/App)]  ◄─── HTTP Response ───◄  [Server (Databases/Compute)]
```

* **The Client:** The device or application that initiates a request to retrieve data or perform an action (e.g., your web browser, a mobile app, or a Python script).
* **The Server:** A high-performance computer or virtual machine hosted in a data center that listens for incoming client requests, runs computations, fetches records from databases, and returns the result.
* **The Network:** The transmission medium (the internet) that routes the requests and responses between them.

---

## What is an API?

**API** stands for **Application Programming Interface**. It is a structured contract and communication bridge that allows two distinct software systems to interact and exchange data.

Instead of writing custom network code for every integration, developers use APIs to query external services (e.g., fetching weather data, processing credit card payments, or generating text responses from an LLM).

---

## The Restaurant Waiter Analogy

To understand how Client-Server architecture and APIs work together, consider the experience of dining at a restaurant:

* **The Client (You):** You sit at a table and look at the menu. You want to order a specific meal.
* **The Server (The Kitchen):** The kitchen contains the ingredients, the ovens, and the chefs. This is where the cooking (computation) happens.
* **The API (The Waiter):** You do not walk into the kitchen to prepare your food. Instead, you give your order to the waiter. The waiter carries your request in a structured format to the kitchen. Once the kitchen prepares the meal, the waiter delivers the food back to your table.

In a software system:
1. Your code (the client) places a request (the order).
2. The API (the waiter) formats the request and delivers it to the remote server (the kitchen).
3. The model or database (the server) runs the computation.
4. The API returns the output data (the food) to your application.

---

## The Power of Abstraction

Using an API provides **abstraction**. As a developer:
* You do not need to understand how the remote server works internally (the "black box").
* You do not need to manage the GPU infrastructure, weights, or database configurations of the provider.
* You only need to understand **what parameters to send in the request** (e.g., model name, temperature, prompt text) and **how to handle the structured data returned** (usually a JSON string).
