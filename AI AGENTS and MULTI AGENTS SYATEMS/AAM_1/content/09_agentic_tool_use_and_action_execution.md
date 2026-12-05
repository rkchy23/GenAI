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
</style>
# Module 9: Agentic Tool Use & Action Execution

In this module, we examine how AI Agents interact with external APIs, databases, and code execution environments through **Tool Use** and the **ReAct (Reasoning + Acting)** execution cycle.

---

## 1. Bridging LLMs to the Real World

While pure LLMs generate text, **Tool Use** transforms them into active digital agents. Tools allow agents to query live databases, execute Python code, call weather APIs, search the web, and book reservations.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Agent as AI Agent (LLM Planner)
    participant WeatherAPI as Weather API
    participant FlightAPI as Flight Booking API
    participant DB as User Database

    User->>Agent: "Book flight to Tokyo & check weather"
    Agent->>Agent: Thought: Need user location & Tokyo weather
    Agent->>DB: Query user profile & preferences
    DB-->>Agent: Returns profile: Prefers direct flights
    Agent->>WeatherAPI: Query Tokyo forecast for next week
    WeatherAPI-->>Agent: Returns 22°C Clear
    Agent->>FlightAPI: Search direct Tokyo flights
    FlightAPI-->>Agent: Returns Flight JL006 $850
    Agent-->>User: "Found Flight JL006 for $850. Tokyo weather is clear (22°C)."
```

---

## 2. Case Study: FlyBot Chatbot vs. Agentic AI

| Feature | Legacy FlyBot Chatbot (Domain-Specific) | Modern Agentic AI Travel Assistant |
| :--- | :--- | :--- |
| **Adaptability** | Rigid hard-coded `if-then` decision flowchart. | Dynamic multi-step planning tailored to user context. |
| **Scope** | Restricted strictly to flight booking lookups. | Expands scope autonomously to query weather, hotels, and baggage policies. |
| **Tool Integration** | No external tool access. | Dynamically invokes Flight APIs, Booking.com, and Google Maps. |
| **Knowledge Acquisition**| Manual code updates required for policy changes. | Dynamically ingests HTML/PDF policy updates in real time. |

---

## 3. The ReAct (Reasoning + Acting) Cycle

Modern agents execute tasks via the **ReAct** loop:

$$\text{Thought} \longrightarrow \text{Action (Tool Call)} \longrightarrow \text{Observation (Tool Output)} \longrightarrow \text{Thought} \longrightarrow \text{Final Answer}$$

```mermaid
flowchart TD
    Thought1["1. Thought: User wants weather and flight info."] --> Action1["2. Action: Call tool 'get_weather(Tokyo)'"]
    Action1 --> Obs1["3. Observation: 'Tokyo: 22°C Clear'"]
    Obs1 --> Thought2["4. Thought: Now check flight availability."]
    Thought2 --> Action2["5. Action: Call tool 'search_flights(Tokyo)'"]
    Action2 --> Obs2["6. Observation: 'Flight JL006 Available'"]
    Obs2 --> Final["7. Final Answer: Deliver consolidated response"]
```

---

## 4. Python Implementation: ReAct Agent Tool Execution Loop

```python
import os
import json
from langchain.tools import Tool
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.0
)

# 1. Tool Function Definitions
def get_weather(city: str) -> str:
    return f"Weather forecast for {city}: 22°C, Sunny with light winds."

def search_flights(destination: str) -> str:
    return f"Flight options to {destination}: JL006 ($850, Direct), NH008 ($920, Direct)."

# 2. Register LangChain Tools
tools = [
    Tool(name="get_weather", func=get_weather, description="Fetch live weather forecast for a city."),
    Tool(name="search_flights", func=search_flights, description="Search flight availability for a destination.")
]

# 3. Execution Simulation Loop
def agent_execution_step(query: str):
    prompt = f"""You are a travel agent. Select the best tool to answer: '{query}'
Available Tools:
- get_weather: Fetch live weather forecast.
- search_flights: Search flight availability.

Return JSON format: {{"tool": "tool_name", "argument": "target_string"}}
"""
    decision_text = llm.invoke(prompt).content
    print("Agent Thought & Decision:\n", decision_text)
    
    # Parse decision (simplified)
    if "get_weather" in decision_text:
        res = get_weather("Tokyo")
    elif "search_flights" in decision_text:
        res = search_flights("Tokyo")
    else:
        res = "No tool needed."
        
    print("\nTool Observation Result:\n", res)
    return res
```
