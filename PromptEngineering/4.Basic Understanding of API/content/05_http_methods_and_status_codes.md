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

# Module 5: HTTP Methods & Status Codes

## Objective
By the end of this module, you will be able to:
* Identify and implement the five core **HTTP Methods** (GET, POST, PUT, PATCH, DELETE).
* Explain why LLM APIs primarily use the **POST** method.
* Interpret the five classes of **HTTP Status Codes** to troubleshoot API request failures.

---

## HTTP Methods (The Verbs of Web APIs)

When a client sends a request to a server, it must specify what action it wants to perform. This action is defined by the **HTTP Method**. Think of these methods as verbs that describe operations on server data resources.

```plaintext
GET    ➔ "Give me data"
POST   ➔ "Process or create new data"
PUT    ➔ "Replace existing data completely"
PATCH  ➔ "Modify existing data partially"
DELETE ➔ "Remove data"
```

1. **GET (Retrieve Data):** Used to read information from the server without modifying anything (e.g., fetching a user's profile picture or reading a list of posts).
2. **POST (Submit Data):** Used to send new data to the server for processing or creation.
   * **LLM API Usage:** Nearly all LLM APIs (like Gemini or ChatGPT) use **POST** requests because you are sending a payload (your prompt, temperature parameters, and chat history) to the model server to generate a response.
3. **PUT (Replace Resource):** Used to update an existing resource completely. You must send the entire payload with updates.
4. **PATCH (Partial Update):** Used to modify only specific fields of an existing resource instead of replacing the entire object.
5. **DELETE (Remove Resource):** Tells the server to destroy a specific record or file.

---

## HTTP Status Codes (The Server's Feedback)

Every HTTP response returned by a server contains a three-digit status code. These codes tell you whether a request succeeded, failed, or requires further action.

### The 5 Classes of Status Codes

* **1xx: Informational (Request Received):** Indicates the request was received and is continuing to process.
  * *100 Continue:* The server received the request headers and is waiting for the body payload.
* **2xx: Success (Request Completed):** The request was successfully received, parsed, and executed.
  * *200 OK:* The standard success response containing the requested data.
  * *201 Created:* The request succeeded and a new resource was created (commonly returned by POST requests).
* **3xx: Redirection (Further Action Needed):** The client must redirect its request to a different address.
  * *301 Moved Permanently:* The resource has been moved to a new URL.
  * *302 Found:* The resource is temporarily located at a different URL.
* **4xx: Client Error (Invalid Request):** The request contains an error made by the client (bad syntax, missing keys, auth failures).
  * *400 Bad Request:* The request payload was malformed or missing parameters.
  * *401 Unauthorized:* The client must authenticate (e.g., your API key is missing or invalid).
  * *403 Forbidden:* The client is authenticated but does not have permission to access that specific resource.
  * *404 Not Found:* The server cannot find the requested URL or resource path.
* **5xx: Server Error (Internal Failure):** The client's request was valid, but the server failed to process it due to an internal error or outage.
  * *500 Internal Server Error:* A generic crash or exception occurred on the server side.
  * *503 Service Unavailable:* The server is overloaded or down for maintenance.
