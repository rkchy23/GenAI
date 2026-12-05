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
# Module 3: Core Anatomy of Modern AI Agents

In this module, we examine the **Anatomy of Modern AI Agents**, break down the 6 cognitive building blocks that power agentic behavior, and contrast standard Generative AI with true Agentic AI.

---

## 1. The 6 Pillars of Agent Cognitive Anatomy

Modern AI Agents function like a cognitive fusion reactor, unifying six core capabilities into an autonomous loop:

```mermaid
graph TD
    subgraph Cognitive Center [LLM Reasoning & Planning Brain]
        Reason[1. LLM Reasoning & Planning<br>Decomposition & Chain-of-Thought]
    end

    subgraph Input Output Tier [Perception & Action Tier]
        Perceive[2. Multimodal Perception<br>NLP, Vision, Intent Parsing] --> Reason
        Reason --> Action[3. Tool Use & Action Execution<br>APIs, Python Code, DBs, Web]
    end

    subgraph Persistence & Adaptation [Memory & Learning Tier]
        Memory[4. Memory Systems<br>Short-Term & Vector Long-Term] <--> Reason
        Learn[5. Learning & Adaptation<br>User Preferences & Feedback] <--> Memory
        Collab[6. Collaboration & Autonomy<br>Human-in-the-Loop & Multi-Agent] <--> Reason
    end
```

### 1. Multimodal Perception
Understands human language, intent, vision, and structured data payloads rather than simple raw sensory signals.

### 2. Reasoning & Planning
Breaks complex high-level goals into sequential sub-tasks, evaluates trade-offs, and dynamically chooses tools.

### 3. Memory Systems
Maintains continuity across turns via short-term conversational context buffers and long-term vector memory indices.

### 4. Learning & Adaptation
Adapts to user habits and preference signals over time (e.g., Spotify AI DJ learning user music taste).

### 5. Tool Use & Action Execution
Acts as a bridge between LLM intelligence and real-world systems by invoking external APIs, executing Python code, and querying databases.

### 6. Collaboration & Autonomy
Executes long-horizon goals independently (AutoGPT) or collaborates in real time with human partners.

---

## 2. GenAI vs. AI Agents vs. Agentic AI

```mermaid
graph LR
    GenAI["GenAI (Creative Engine)<br>- One-shot text generation<br>- Reactive to prompts"] --> AIAgent["AI Agents (Task Executors)<br>- Understands goals & uses tools<br>- Executes specific tasks"]
    AIAgent --> AgenticAI["Agentic AI (True Collaborators)<br>- Long-term memory & learning<br>- Autonomous multi-agent teams"]
```

| Parameter | GenAI (Creative Engine) | AI Agents (Task Executors) | Agentic AI (True Collaborators) |
| :--- | :--- | :--- | :--- |
| **Core Ability** | Generates text, images, or code. | Understands goals, uses tools, takes action. | Plans, adapts, collaborates, learns from experience. |
| **Trigger** | Requires explicit user prompt every time. | Executes when assigned a defined task. | Self-manages broad, long-term objectives. |
| **Memory** | None (One-shot outputs). | Limited (Short-term conversation context). | Long-term & evolving vector DB memory. |
| **Example Task** | Write a poem or blog post. | Book a flight and add it to Google Calendar. | Build, test, and deploy a full recipe web app. |
| **Human Role** | Proactive (Instruct every step). | Guiding (Assign task, agent executes). | Partnering (Co-create and refine together). |
| **Analogy** | Writer waiting for prompts. | Personal assistant following orders. | Project manager & adaptive teammate. |
