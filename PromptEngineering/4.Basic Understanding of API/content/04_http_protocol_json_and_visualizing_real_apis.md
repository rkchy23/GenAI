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
# Module 4: HTTP Protocol, JSON, & Visualizing Real APIs

## Objective
By the end of this module, you will be able to:
* Explain what **JSON** is and describe its structural syntax (keys, values, arrays, nested objects).
* Define the **HTTP** protocol and describe how it acts as a delivery system for web APIs.
* Make a manual API request in a browser to inspect a JSON payload.

---

## What is JSON?

**JSON** stands for **JavaScript Object Notation**. Despite its name, JSON is not a programming language; it is a lightweight, human-readable, text-based format used to store and exchange structured data between applications over a network.

### The Medical Form Analogy
Think of JSON as a digital clipboard form at a medical clinic:
* The form lists labels (e.g., *First Name*, *Age*, *Symptoms*, *Smoker*).
* Beside each label, you write your specific information.
* This structure allows the clinic staff to quickly locate and extract your details.

JSON organizes data into **key-value pairs**:

```json
{
  "name": "Nikhil",
  "age": 22,
  "interests": ["AI", "Coding", "Space"],
  "is_student": true
}
```

* **Keys:** Must be strings enclosed in double quotes (e.g., `"name"`, `"age"`).
* **Values:** Can be strings, numbers, booleans (`true`/`false`), arrays (lists), or nested JSON objects.

---

## What is HTTP?

**HTTP (Hypertext Transfer Protocol)** is the underlying set of rules that defines how messages are formatted and transmitted across the web. It dictates how clients structure requests and how servers compile responses.

* **Analogy:** The postal system's shipping guidelines. It specifies exactly how to write the recipient's address, where to place the stamp, and how to seal the parcel to ensure it is routed correctly.

Without a shared protocol like HTTP, a Python client might structure data differently than a Java server, causing communication errors.

---

## Hands-on: Visualizing a Real API Response

Let's test an API and inspect a JSON response using only your web browser.

### Step-by-Step Instructions
1. **Open Browser:** Open Chrome, Safari, Firefox, or Edge.
2. **Navigate to Endpoint:** Paste the following mock API URL into the address bar and press Enter:
   `https://jsonplaceholder.typicode.com/users/1`
3. **Inspect JSON Output:** You will see a structured response on your screen:

```json
{
  "id": 1,
  "name": "Leanne Graham",
  "username": "Bret",
  "email": "Sincere@april.biz",
  "address": {
    "street": "Kulas Light",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874"
  },
  "phone": "1-770-736-8031 x56442",
  "website": "hildegard.org",
  "company": {
    "name": "Romaguera-Crona",
    "catchPhrase": "Multi-layered client-server neural-net"
  }
}
```

### Mapping the Concepts
* **The Client:** Your web browser, which initiated an HTTP request when you pressed Enter.
* **The Server:** The remote computer hosted by `jsonplaceholder.typicode.com`.
* **The API Endpoint:** The URL path `/users/1`. The server's routing rules state: *"If a client sends a GET request to this path, return the details of user ID 1 in JSON format."*
* **The Payload:** The returned JSON object containing user details (name, email, city, etc.).
