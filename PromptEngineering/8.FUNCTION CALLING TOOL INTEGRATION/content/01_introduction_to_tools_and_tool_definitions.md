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

# Module 1: Introduction to Tools & Tool Definitions

## Objective
By the end of this module, you will be able to:
- Explain why function calling is essential to bypass Large Language Model (LLM) limitations like the **Knowledge Cutoff**.
- Categorize tools into three types: **Data Retrieval**, **Computation**, and **Action** tools.
- Design a structured **Tool Card** definition containing a Name, Description, Input Schema, and Output Structure.
- Differentiate between a tool's JSON schema interface and its actual Python implementation.

---

## The Knowledge Cutoff Bottleneck

Large Language Models (LLMs) are trained on massive historical text corpora up to a specific date (e.g., January 2025 for Gemini models). Consequently, the model has a **Knowledge Cutoff**:
- It does not know about real-world events, stock movements, or weather conditions that occurred after its training cutoff date.
- If you ask a raw model, *"What is the current price of Tesla stock?"* or *"Who won the game yesterday?"*, it cannot access this information and may hallucinate an outdated or incorrect answer.

To make LLMs useful in dynamic, real-world software, we must give them **Tools** (interfaces to external APIs, databases, and compute runtimes).

```plaintext
[Plain LLM]:   Locked Room ➔ Pre-trained weights ➔ Outdated Knowledge
[Tool-Enabled]: Visual Eyes ➔ API Integrations   ➔ Real-time Execution
```

Tools act as the model's **hands and eyes**, letting it fetch live data, run computations, and execute real-world operations rather than just predicting text.

---

## Three Core Types of Tools

### 1. Data Retrieval Tools (Giving AI "Eyes")
Tools that pull real-time or external database records into the prompt context.
- **Use Cases:** Fetching today's stock price, reading news headlines, or querying customer records.
- **Examples:** Google Search API, database queries.

### 2. Computation Tools (Giving AI a "Calculator")
Tools that perform deterministic mathematical calculations or run code. Since LLMs are token predictors, they frequently make errors on large-digit arithmetic.
- **Use Cases:** Currency conversions, mortgage interest calculations, or code execution.
- **Examples:** Python REPL (Read-Eval-Print Loop), Math APIs.

### 3. Action Tools (Giving AI "Hands")
Tools that allow the LLM to commit state changes in external applications.
- **Use Cases:** Scheduling meetings, sending notifications, or booking flights.
- **Examples:** Google Calendar API, Slack webhooks, SendGrid API.

---

## Anatomy of a Tool Definition (The Tool Card)

A tool is composed of two parts:
1. **The Tool Card (UI Schema):** A JSON description that tells the LLM what the tool is, when to use it, and what parameters it requires.
2. **The Implementation (Engine):** The actual backend code (e.g., a Python function) that runs when the model requests it.

```plaintext
                      ┌───────────────────────────────────────┐
                      │              USER QUERY               │
                      └──────────────────┬────────────────────┘
                                         ▼
                      ┌───────────────────────────────────────┐
                      │                  LLM                  │
                      │   Reads Tool Cards, Matches Intent,   │
                      │      Outputs Structured JSON Call     │
                      └──────────────────┬────────────────────┘
                                         ▼
                      ┌───────────────────────────────────────┐
                      │            DEVELOPER BACKEND          │
                      │  Parses JSON Call, Executes Python,   │
                      │       Returns API Structured Data     │
                      └──────────────────┬────────────────────┘
                                         ▼
                      ┌───────────────────────────────────────┐
                      │                  LLM                  │
                      │    Synthesizes Final Answer for User   │
                      └───────────────────────────────────────┘
```

### Core Components of a Tool Definition:
1. **Name:** A unique, `camelCase` or `snake_case` string identifying the function (e.g., `get_weather_info`).
2. **Description:** A detailed text block explaining what the tool does and when the LLM should invoke it.
3. **Parameters Schema:** A JSON Schema defining input argument names, data types, descriptions, and whether they are required or optional.
4. **Output Structure (Recommended):** The schema of the data returned to the model after execution.

---

## Case Study: Weather Tool Card Schema

Here is the Tool Card specification for a weather-fetching tool:

```json
{
  "name": "get_weather_info",
  "description": "Fetches current or forecast weather for a given city and optional date. Use when the user asks about temperature, rain, forecasts, or carrying an umbrella.",
  "parameters": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "Name of the city (e.g., Gurugram, Delhi)"
      },
      "date": {
        "type": "string",
        "description": "Date in YYYY-MM-DD format (optional; defaults to today)"
      }
    },
    "required": ["city"]
  }
}
```

---

## Implementing the Backend Function

The Tool Card only tells the model how to request a call. We must write the actual Python logic to execute it. Here is an implementation using the OpenWeatherMap API:

```python
import requests
from datetime import datetime

OPENWEATHER_API_KEY = "YOUR_API_KEY"

def get_weather_info(city: str, date: str = None) -> dict:
    """
    Fetch current or forecast weather for a given city and optional date.
    
    Parameters:
        city (str): Name of the city (e.g., 'Gurugram')
        date (str, optional): Date in YYYY-MM-DD format. Defaults to today.
        
    Returns:
        dict: Weather details (temperature, conditions, humidity)
    """
    # If no date is provided or it matches today, fetch current weather
    if not date or date == datetime.today().strftime('%Y-%m-%d'):
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    else:
        # Fetch weather forecast
        url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
        
    response = requests.get(url)
    data = response.json()
    
    if response.status_code == 200:
        if "weather" in data:  # Current weather response
            return {
                "temperature": f"{data['main']['temp']} °C",
                "condition": data['weather'][0]['description'],
                "humidity": f"{data['main']['humidity']}%",
                "source": "OpenWeatherAPI"
            }
        else:  # Forecast response parsing
            return {
                "message": "Forecast details available; refine filter for specific dates.",
                "source": "OpenWeatherAPI"
            }
    else:
        raise Exception(f"API Error: {data.get('message', 'Unknown failure')}")
```
