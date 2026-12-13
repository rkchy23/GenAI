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

# Module 3: Backend Architectures: Serverful vs. Serverless APIs

## Objective
By the end of this module, you will be able to:
* Compare the architecture and billing models of **Serverful** and **Serverless** APIs.
* Explain how LLMs are deployed under each model.
* Analyze the trade-offs (latency, cost, infrastructure overhead, scaling) of each hosting model.

---

## API Hosting Models

The backend logic of an API must run on a physical computer. How that computer is provisioned, managed, and billed falls into two primary paradigms: **Serverful** and **Serverless**.

---

## Serverful APIs (Always-On Infrastructure)

In a **Serverful** model, your API code is hosted on a dedicated physical server, Virtual Machine (VM), or container cluster. This server runs continuously (24/7), listening for incoming network requests.

* **Analogy:** A restaurant kitchen that stays fully staffed and open 24 hours a day, even during hours when no customers order food.

### LLM Deployment Example
If you download a model (like Llama 3 or Mistral), write a Python script using Flask or FastAPI to wrap it, deploy it to a dedicated GPU instance on AWS EC2, and configure it to stay online, you are running a **Serverful API**.

### Pros
* **Consistent Latency:** The model is pre-loaded into GPU memory. There are no delay spikes on the first request (no "cold starts").
* **Full Control:** You manage the hardware configuration, fine-tuning scripts, weights, and operating system security.

### Cons
* **High Idle Cost:** You pay for the virtual machine hourly, even when zero users are calling the API.
* **Scaling Complexity:** Handling traffic spikes requires manual configuration of load balancers and autoscaling groups.

---

## Serverless APIs (On-Demand Execution)

In a **Serverless** model, you write the application logic and deploy it to a cloud provider. You do not provision, monitor, or manage any physical servers. The cloud provider automatically spins up container instances to run your code when a request arrives, handles scaling, and tears the containers down when idle.

* **Analogy:** A digital vending machine. It consumes minimal power when idle. When a customer inserts coins and makes a selection, it executes the mechanical drop on-demand, and then goes back to standby mode.

### LLM Deployment Example
When you call the Google Gemini API using their SDK, you are hitting a serverless endpoint. Google’s cloud automatically spins up inference engines, loads weights, processes your prompt, returns the text response, and releases the hardware resources.

### Pros
* **Highly Cost-Efficient:** You are billed only for the execution time (per token/millisecond). There is no idle container charge.
* **Infinite Scalability:** The platform automatically scales from 1 query to 1 million queries without any manual configuration.
* **No Infrastructure Management:** The developer focuses entirely on application code.

### Cons
* **Cold Starts:** If the API has not been invoked recently, there may be a latency delay on the first call while the container spins up and loads dependencies.
* **Vendor Lock-In:** Your logic is tightly integrated with the provider's serverless infrastructure (e.g., AWS Lambda, Google Cloud Functions).

---

## Comparison Summary

| Feature | Serverful APIs | Serverless APIs |
| :--- | :--- | :--- |
| **Server Management** | You manage VMs, OS patches, and scaling. | Provider manages all underlying servers. |
| **Billing Model** | Pay a flat rate per hour/month for the VM. | Pay only for active execution time/tokens. |
| **Autoscaling** | Manual setup; slower to scale to traffic spikes. | Instant and automatic scaling out-of-the-box. |
| **First-Request Latency** | **Low:** Server is always warm. | **Variable:** Subject to "cold start" delays. |
| **Best For** | Heavy models, custom hardware, constant workloads. | Event-driven apps, chatbots, prototype deployments. |
